# Alerta de Bateria

App Android que acompanha a porcentagem da bateria e avisa quando ela chega ao ponto que você escolheu.

- Um aviso ao **carregar** até um limite (padrão: 80%) e outro ao **descarregar** até um limite (padrão: 20%). Cada um pode ser desligado.
- Funciona com o app fechado e volta sozinho depois de reiniciar o aparelho.
- Cada aviso toca uma vez e é rearmado quando o carregador é conectado ou desconectado, ou quando um limite muda.
- Android 8.0 ou mais recente. Sem acesso à internet.

## Compilar

Abra esta pasta no Android Studio ou, com o SDK do Android instalado:

```
./gradlew assembleDebug        # app/build/outputs/apk/debug/app-debug.apk
./gradlew testDebugUnitTest    # testes
```

## Como funciona

O Android só informa mudanças de bateria a apps em execução, então `BatteryService` roda em primeiro plano, com uma notificação fixa e silenciosa. `AlertRule` decide quando avisar e não depende do Android.

Alguns fabricantes (Xiaomi, Samsung, Motorola etc.) encerram apps em segundo plano. Se os avisos pararem, tire o app da otimização de bateria nas configurações do aparelho.
