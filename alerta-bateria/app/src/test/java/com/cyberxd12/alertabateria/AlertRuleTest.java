package com.cyberxd12.alertabateria;

import static com.cyberxd12.alertabateria.AlertRule.Alert.HIGH;
import static com.cyberxd12.alertabateria.AlertRule.Alert.LOW;
import static com.cyberxd12.alertabateria.AlertRule.Alert.NONE;
import static org.junit.Assert.assertEquals;

import org.junit.Test;

public class AlertRuleTest {

    private final AlertRule rule = new AlertRule(80, 20);

    @Test
    public void avisaUmaVezAoCarregarAteOLimite() {
        assertEquals(NONE, rule.onBattery(79, true));
        assertEquals(HIGH, rule.onBattery(80, true));
        assertEquals(NONE, rule.onBattery(81, true));
    }

    @Test
    public void avisaUmaVezAoDescarregarAteOLimite() {
        assertEquals(NONE, rule.onBattery(21, false));
        assertEquals(LOW, rule.onBattery(20, false));
        assertEquals(NONE, rule.onBattery(19, false));
    }

    @Test
    public void avisaMesmoSeONivelPularOLimite() {
        assertEquals(NONE, rule.onBattery(78, true));
        assertEquals(HIGH, rule.onBattery(83, true));
    }

    @Test
    public void oscilacaoNoLimiteNaoRepeteOAviso() {
        assertEquals(HIGH, rule.onBattery(80, true));
        assertEquals(NONE, rule.onBattery(79, true));
        assertEquals(NONE, rule.onBattery(80, true));
    }

    @Test
    public void trocarOCarregadorRearmaOAviso() {
        assertEquals(HIGH, rule.onBattery(80, true));
        assertEquals(NONE, rule.onBattery(80, false));
        assertEquals(HIGH, rule.onBattery(80, true));
    }

    @Test
    public void direcaoErradaNaoAvisa() {
        assertEquals(NONE, rule.onBattery(90, false));
        assertEquals(NONE, rule.onBattery(10, true));
    }

    @Test
    public void limiteDesligadoNaoAvisa() {
        AlertRule off = new AlertRule(AlertRule.OFF, AlertRule.OFF);
        assertEquals(NONE, off.onBattery(100, true));
        assertEquals(NONE, off.onBattery(1, false));
    }
}
