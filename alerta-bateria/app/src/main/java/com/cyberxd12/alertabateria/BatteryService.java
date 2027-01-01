package com.cyberxd12.alertabateria;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.pm.ServiceInfo;
import android.os.Build;
import android.os.IBinder;

/**
 * Acompanha a bateria em primeiro plano. O Android só entrega
 * ACTION_BATTERY_CHANGED a receivers registrados em tempo de execução, então é
 * preciso manter um serviço vivo para avisar com o app fechado.
 */
public class BatteryService extends Service {

    static final String CHANNEL_STATUS = "status";
    static final String CHANNEL_ALERT = "alert";
    static final int ID_STATUS = 1;
    static final int ID_ALERT = 2;

    private AlertRule rule;
    private BatteryState state;

    private final BroadcastReceiver receiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            onBattery(BatteryState.from(intent));
        }
    };

    /** Inicia o serviço ou, se ele já estiver rodando, aplica os novos limites. */
    static void start(Context context) {
        context.startForegroundService(new Intent(context, BatteryService.class));
    }

    static void stop(Context context) {
        context.stopService(new Intent(context, BatteryService.class));
    }

    static void createChannels(Context context) {
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        NotificationChannel status = new NotificationChannel(CHANNEL_STATUS,
                context.getString(R.string.channel_status), NotificationManager.IMPORTANCE_LOW);
        status.setShowBadge(false);
        NotificationChannel alert = new NotificationChannel(CHANNEL_ALERT,
                context.getString(R.string.channel_alert), NotificationManager.IMPORTANCE_HIGH);
        alert.enableVibration(true);
        manager.createNotificationChannel(status);
        manager.createNotificationChannel(alert);
    }

    @Override
    public void onCreate() {
        super.onCreate();
        createChannels(this);
        rule = new Settings(this).toRule();
        // O evento é "sticky": o registro já devolve o estado atual.
        state = BatteryState.from(
                registerReceiver(receiver, new IntentFilter(Intent.ACTION_BATTERY_CHANGED)));
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            startForeground(ID_STATUS, statusNotification(),
                    ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE);
        } else {
            startForeground(ID_STATUS, statusNotification());
        }
        rule = new Settings(this).toRule();
        checkAlert();
        return START_STICKY;
    }

    @Override
    public void onDestroy() {
        unregisterReceiver(receiver);
        super.onDestroy();
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }

    private void onBattery(BatteryState next) {
        if (next == null) {
            return;
        }
        // O evento também chega por mudança de temperatura e tensão; ignora esses.
        boolean changed = state == null
                || state.level != next.level || state.plugged != next.plugged;
        state = next;
        if (changed) {
            getSystemService(NotificationManager.class).notify(ID_STATUS, statusNotification());
            checkAlert();
        }
    }

    private void checkAlert() {
        if (state == null) {
            return;
        }
        switch (rule.onBattery(state.level, state.plugged)) {
            case HIGH:
                alert(R.string.alert_high_title, R.string.alert_high_text);
                break;
            case LOW:
                alert(R.string.alert_low_title, R.string.alert_low_text);
                break;
            default:
                break;
        }
    }

    private void alert(int title, int text) {
        Notification notification = base(CHANNEL_ALERT)
                .setContentTitle(getString(title, state.level))
                .setContentText(getString(text))
                .setCategory(Notification.CATEGORY_ALARM)
                .setAutoCancel(true)
                .build();
        getSystemService(NotificationManager.class).notify(ID_ALERT, notification);
    }

    private Notification statusNotification() {
        String title = state == null
                ? getString(R.string.app_name)
                : getString(R.string.status_title, state.level);
        return base(CHANNEL_STATUS)
                .setContentTitle(title)
                .setContentText(getString(R.string.status_text))
                .setOngoing(true)
                .build();
    }

    private Notification.Builder base(String channel) {
        PendingIntent open = PendingIntent.getActivity(this, 0,
                new Intent(this, MainActivity.class), PendingIntent.FLAG_IMMUTABLE);
        return new Notification.Builder(this, channel)
                .setSmallIcon(R.drawable.ic_battery)
                .setContentIntent(open);
    }
}
