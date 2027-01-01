package com.cyberxd12.alertabateria;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertNull;
import static org.robolectric.Shadows.shadowOf;

import android.app.Notification;
import android.app.NotificationManager;
import android.content.Context;
import android.content.Intent;
import android.os.BatteryManager;
import android.os.Looper;

import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.Robolectric;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.RuntimeEnvironment;
import org.robolectric.annotation.Config;

@RunWith(RobolectricTestRunner.class)
@Config(sdk = 34)
public class BatteryServiceTest {

    private Context context;

    @Before
    public void setUp() {
        context = RuntimeEnvironment.getApplication();
        new Settings(context).setHigh(75);
    }

    @Test
    public void notificaQuandoABateriaChegaAoPontoEscolhido() {
        battery(74);
        Robolectric.buildService(BatteryService.class).create().startCommand(0, 1);
        assertEquals("Bateria em 74%", title(BatteryService.ID_STATUS));
        assertNull(notification(BatteryService.ID_ALERT));

        battery(75);
        assertEquals("Bateria em 75%", title(BatteryService.ID_STATUS));
        assertEquals("Bateria chegou a 75%", title(BatteryService.ID_ALERT));
    }

    @Test
    public void novoLimiteValeComOServicoRodando() {
        battery(60);
        var service = Robolectric.buildService(BatteryService.class).create().startCommand(0, 1);
        assertNull(notification(BatteryService.ID_ALERT));

        new Settings(context).setHigh(60);
        service.startCommand(0, 2);
        assertNotNull(notification(BatteryService.ID_ALERT));
    }

    @Test
    public void reiniciarOAparelhoSoRetomaSeEstavaLigado() {
        Intent boot = new Intent(Intent.ACTION_BOOT_COMPLETED);
        new BootReceiver().onReceive(context, boot);
        assertNull(shadowOf(RuntimeEnvironment.getApplication()).getNextStartedService());

        new Settings(context).setMonitoring(true);
        new BootReceiver().onReceive(context, boot);
        assertNotNull(shadowOf(RuntimeEnvironment.getApplication()).getNextStartedService());
    }

    private void battery(int level) {
        context.sendStickyBroadcast(new Intent(Intent.ACTION_BATTERY_CHANGED)
                .putExtra(BatteryManager.EXTRA_LEVEL, level)
                .putExtra(BatteryManager.EXTRA_SCALE, 100)
                .putExtra(BatteryManager.EXTRA_PLUGGED, BatteryManager.BATTERY_PLUGGED_AC));
        shadowOf(Looper.getMainLooper()).idle();
    }

    private Notification notification(int id) {
        return shadowOf(context.getSystemService(NotificationManager.class)).getNotification(id);
    }

    private String title(int id) {
        return notification(id).extras.getString(Notification.EXTRA_TITLE);
    }
}
