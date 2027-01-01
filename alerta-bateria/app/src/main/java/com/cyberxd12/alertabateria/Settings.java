package com.cyberxd12.alertabateria;

import android.content.Context;
import android.content.SharedPreferences;

/** Preferências do usuário, guardadas no aparelho. */
final class Settings {

    private final SharedPreferences prefs;

    Settings(Context context) {
        prefs = context.getSharedPreferences("settings", Context.MODE_PRIVATE);
    }

    boolean isMonitoring() { return prefs.getBoolean("monitoring", false); }
    void setMonitoring(boolean on) { prefs.edit().putBoolean("monitoring", on).apply(); }

    boolean isHighOn() { return prefs.getBoolean("highOn", true); }
    void setHighOn(boolean on) { prefs.edit().putBoolean("highOn", on).apply(); }

    int getHigh() { return prefs.getInt("high", 80); }
    void setHigh(int percent) { prefs.edit().putInt("high", percent).apply(); }

    boolean isLowOn() { return prefs.getBoolean("lowOn", true); }
    void setLowOn(boolean on) { prefs.edit().putBoolean("lowOn", on).apply(); }

    int getLow() { return prefs.getInt("low", 20); }
    void setLow(int percent) { prefs.edit().putInt("low", percent).apply(); }

    AlertRule toRule() {
        return new AlertRule(
                isHighOn() ? getHigh() : AlertRule.OFF,
                isLowOn() ? getLow() : AlertRule.OFF);
    }
}
