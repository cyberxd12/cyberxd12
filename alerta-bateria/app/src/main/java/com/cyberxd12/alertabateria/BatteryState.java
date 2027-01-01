package com.cyberxd12.alertabateria;

import android.content.Intent;
import android.os.BatteryManager;

/** Leitura do evento ACTION_BATTERY_CHANGED. */
final class BatteryState {

    final int level;
    final boolean plugged;

    private BatteryState(int level, boolean plugged) {
        this.level = level;
        this.plugged = plugged;
    }

    /** Devolve null se o evento não trouxer um nível válido. */
    static BatteryState from(Intent intent) {
        if (intent == null) {
            return null;
        }
        int level = intent.getIntExtra(BatteryManager.EXTRA_LEVEL, -1);
        int scale = intent.getIntExtra(BatteryManager.EXTRA_SCALE, -1);
        if (level < 0 || scale <= 0) {
            return null;
        }
        boolean plugged = intent.getIntExtra(BatteryManager.EXTRA_PLUGGED, 0) != 0;
        return new BatteryState(level * 100 / scale, plugged);
    }
}
