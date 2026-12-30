package sample.dashboard;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

public class Dashboard extends Activity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        boolean premium = getIntent().getBooleanExtra("premium", false);
        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setPadding(32, 180, 32, 32);
        Button menu = new Button(this);
        menu.setText("Open menu");
        layout.addView(menu);
        menu.setOnClickListener(view -> {
            menu.setEnabled(false);
            if (premium) {
                Button export = new Button(this);
                export.setText("Premium export");
                layout.addView(export);
            }
            TextView status = new TextView(this);
            status.setText(premium ? "Premium access" : "Standard access");
            layout.addView(status);
        });
        setContentView(layout);
    }
}
