package com.cyberxd12.alertabateria;

/**
 * Decide quando avisar. Não depende do Android, para ser fácil de testar.
 *
 * Cada aviso toca uma vez só e é rearmado quando o carregador é conectado ou
 * desconectado. Assim, uma bateria oscilando entre 79% e 80% não repete o aviso.
 */
final class AlertRule {

    enum Alert { NONE, HIGH, LOW }

    /** Valor de limite que desliga o aviso correspondente. */
    static final int OFF = -1;

    private final int highLimit;
    private final int lowLimit;
    private Boolean lastPlugged;
    private boolean fired;

    AlertRule(int highLimit, int lowLimit) {
        this.highLimit = highLimit;
        this.lowLimit = lowLimit;
    }

    Alert onBattery(int level, boolean plugged) {
        if (lastPlugged == null || lastPlugged != plugged) {
            lastPlugged = plugged;
            fired = false;
        }
        if (fired) {
            return Alert.NONE;
        }
        if (plugged && highLimit != OFF && level >= highLimit) {
            fired = true;
            return Alert.HIGH;
        }
        if (!plugged && lowLimit != OFF && level <= lowLimit) {
            fired = true;
            return Alert.LOW;
        }
        return Alert.NONE;
    }
}
