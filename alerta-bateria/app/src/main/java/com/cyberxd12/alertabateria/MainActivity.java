package com.cyberxd12.alertabateria;

import android.Manifest;
import android.app.Activity;
import android.app.NotificationManager;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.Bundle;
import android.widget.SeekBar;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;

import java.util.function.IntConsumer;

public class MainActivity extends Activity {

    private static final int REQUEST_NOTIFICATIONS = 1;

    private Settings settings;
    private Switch monitoring;

    private final BroadcastReceiver receiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            showBattery(BatteryState.from(intent));
        }
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        settings = new Settings(this);
        BatteryService.createChannels(this);

        Switch high = findViewById(R.id.high_switch);
        high.setChecked(settings.isHighOn());
        high.setOnCheckedChangeListener((view, on) -> {
            settings.setHighOn(on);
            findViewById(R.id.high_seek).setEnabled(on);
            applyToService();
        });
        setUpSeek(R.id.high_seek, R.id.high_value, settings.getHigh(), settings::setHigh);
        findViewById(R.id.high_seek).setEnabled(settings.isHighOn());

        Switch low = findViewById(R.id.low_switch);
        low.setChecked(settings.isLowOn());
        low.setOnCheckedChangeListener((view, on) -> {
            settings.setLowOn(on);
            findViewById(R.id.low_seek).setEnabled(on);
            applyToService();
        });
        setUpSeek(R.id.low_seek, R.id.low_value, settings.getLow(), settings::setLow);
        findViewById(R.id.low_seek).setEnabled(settings.isLowOn());

        monitoring = findViewById(R.id.monitoring_switch);
        monitoring.setChecked(settings.isMonitoring());
        monitoring.setOnCheckedChangeListener((view, on) -> setMonitoring(on));

        findViewById(R.id.sound_button).setOnClickListener(view -> startActivity(
                new Intent(android.provider.Settings.ACTION_CHANNEL_NOTIFICATION_SETTINGS)
                        .putExtra(android.provider.Settings.EXTRA_APP_PACKAGE, getPackageName())
                        .putExtra(android.provider.Settings.EXTRA_CHANNEL_ID,
                                BatteryService.CHANNEL_ALERT)));
    }

    @Override
    protected void onStart() {
        super.onStart();
        showBattery(BatteryState.from(
                registerReceiver(receiver, new IntentFilter(Intent.ACTION_BATTERY_CHANGED))));
        if (settings.isMonitoring()) {
            if (canNotify()) {
                // Garante que o serviço volte caso o sistema o tenha encerrado.
                BatteryService.start(this);
            } else {
                // A permissão foi retirada nas configurações: não fingir que avisa.
                monitoring.setChecked(false);
            }
        }
    }

    @Override
    protected void onStop() {
        unregisterReceiver(receiver);
        super.onStop();
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] results) {
        if (requestCode == REQUEST_NOTIFICATIONS) {
            if (canNotify()) {
                monitoring.setChecked(true);
            } else {
                Toast.makeText(this, R.string.permission_needed, Toast.LENGTH_LONG).show();
            }
        }
    }

    private void setMonitoring(boolean on) {
        if (on && !canNotify()) {
            monitoring.setChecked(false);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU
                    && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)
                    != PackageManager.PERMISSION_GRANTED) {
                requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS},
                        REQUEST_NOTIFICATIONS);
            } else {
                Toast.makeText(this, R.string.permission_needed, Toast.LENGTH_LONG).show();
            }
            return;
        }
        settings.setMonitoring(on);
        if (on) {
            BatteryService.start(this);
        } else {
            BatteryService.stop(this);
        }
    }

    private boolean canNotify() {
        return getSystemService(NotificationManager.class).areNotificationsEnabled();
    }

    private void applyToService() {
        if (settings.isMonitoring()) {
            BatteryService.start(this);
        }
    }

    private void setUpSeek(int seekId, int valueId, int initial, IntConsumer save) {
        SeekBar seek = findViewById(seekId);
        TextView value = findViewById(valueId);
        seek.setProgress(initial);
        value.setText(getString(R.string.percent, initial));
        seek.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            private boolean dragging;

            @Override
            public void onProgressChanged(SeekBar bar, int progress, boolean fromUser) {
                value.setText(getString(R.string.percent, progress));
                // Teclado e leitor de tela mudam o valor sem arrastar.
                if (fromUser && !dragging) {
                    commit(progress);
                }
            }

            @Override
            public void onStartTrackingTouch(SeekBar bar) {
                dragging = true;
            }

            @Override
            public void onStopTrackingTouch(SeekBar bar) {
                dragging = false;
                // Só aplica ao soltar, para não avisar no meio do arraste.
                commit(bar.getProgress());
            }

            private void commit(int progress) {
                save.accept(progress);
                applyToService();
            }
        });
    }

    private void showBattery(BatteryState state) {
        if (state == null) {
            return;
        }
        ((TextView) findViewById(R.id.level)).setText(getString(R.string.percent, state.level));
        ((TextView) findViewById(R.id.plugged)).setText(
                state.plugged ? R.string.plugged : R.string.unplugged);
    }
}
