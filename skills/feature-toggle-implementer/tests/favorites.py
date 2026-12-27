"""Small executable model of the no-cache Favorites example."""


class Favorites:
    def __init__(self, provider):
        self.provider = provider
        self.saved = {}
        self.sync_requests = []

    def enabled(self, account):
        try:
            return self.provider(account, 'FAVORITES_ENABLED') is True
        except ConnectionError:
            return False

    def button_visible(self, account):
        return self.enabled(account)

    def open_link(self, account):
        if not self.enabled(account):
            return 'Home', []
        return 'Favorites', self.saved.get(account, [])

    def scheduled_sync(self, account):
        if self.enabled(account):
            self.sync_requests.append(account)
