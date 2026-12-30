const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const { chromium } = require('playwright-core');

let browser;
before(async () => { browser = await chromium.launch({ channel: 'chrome' }); });
after(async () => { await browser?.close(); });

async function dashboard(t, account, { leak = false, duplicate = false } = {}) {
  const context = await browser.newContext();
  const requests = [];
  let release;
  const gate = new Promise(resolve => { release = resolve; });
  t.after(async () => {
    release();
    try { await context.unrouteAll({ behavior: 'wait' }); }
    finally { await context.close(); }
  });
  const page = await context.newPage();
  page.setDefaultTimeout(4000);
  await context.route('**/*', async route => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.origin !== 'https://fixture.invalid') return route.abort();
    if (url.pathname === '/') return route.fulfill({
      contentType: 'text/html',
      body: `
        <button id="menu">Open menu</button>
        <button id="premium" hidden>Premium export</button>
        <button id="send">Export</button>
        <p role="status">Dashboard</p>
        <script>
          const message = document.querySelector('[role=status]');
          document.querySelector('#menu').onclick = async () => {
            message.textContent = 'Checking access';
            const access = await (await fetch('/access')).text();
            document.querySelector('#premium').hidden = access !== 'Premium' && !${leak};
            message.textContent = access + ' access';
          };
          document.querySelector('#send').onclick = async () => {
            message.textContent = 'Exporting';
            const submit = () => fetch('/export', { method: 'POST', body: 'report' });
            await submit();
            if (${duplicate}) await submit();
            message.textContent = 'Export complete';
          };
        </script>`
    });
    if (url.pathname === '/export') requests.push([request.method(), request.postData()]);
    else if (url.pathname !== '/access') return route.abort();
    await gate;
    return route.fulfill({ body: account });
  });
  await page.goto('https://fixture.invalid/');
  return {
    release, requests,
    click: name => page.getByRole('button', { name, exact: true }).click(),
    status: text => page.getByRole('status')
      .filter({ hasText: new RegExp('^' + text + '$') }).waitFor({ state: 'visible' }),
    premium: page.getByRole('button', { name: 'Premium export', exact: true })
  };
}

async function assertStandard(ui) {
  await ui.status('Standard access');
  assert.equal(await ui.premium.isVisible(), false, 'premium action exposed');
}

function assertSingleSubmission(ui) {
  assert.deepEqual(ui.requests, [['POST', 'report']], 'unexpected export requests');
}

test('standard access hides premium export after permissions resolve', async t => {
  // Arrange
  const ui = await dashboard(t, 'Standard');
  // Act
  await ui.click('Open menu');
  // Assert
  await ui.status('Checking access');
  ui.release();
  await assertStandard(ui);
});

test('the absence check catches a late permission leak', async t => {
  // Arrange
  const ui = await dashboard(t, 'Standard', { leak: true });
  // Act
  await ui.click('Open menu');
  // Assert
  ui.release();
  await assert.rejects(assertStandard(ui), /premium action exposed/);
});

test('premium access exposes the same control', async t => {
  // Arrange
  const ui = await dashboard(t, 'Premium');
  // Act
  await ui.click('Open menu');
  // Assert
  ui.release();
  await ui.status('Premium access');
  assert.equal(await ui.premium.isVisible(), true);
});

test('progress remains visible until export completes', async t => {
  // Arrange
  const ui = await dashboard(t, 'Standard');
  // Act
  await ui.click('Export');
  // Assert
  await ui.status('Exporting');
  ui.release();
  await ui.status('Export complete');
});

test('one click submits exactly one report', async t => {
  // Arrange
  const ui = await dashboard(t, 'Standard');
  // Act
  await ui.click('Export');
  // Assert
  ui.release();
  await ui.status('Export complete');
  assertSingleSubmission(ui);
});

test('a duplicate submission is detected despite a successful receipt', async t => {
  // Arrange
  const ui = await dashboard(t, 'Standard', { duplicate: true });
  // Act
  await ui.click('Export');
  // Assert
  ui.release();
  await ui.status('Export complete');
  assert.throws(() => assertSingleSubmission(ui), /unexpected export requests/);
});
