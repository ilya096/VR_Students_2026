# Режим игры с нужным VR-персонажем · `BP_StudentVRGameMode`

[К справочнику](../README.md) · Ходьба и руки в VR

На карте выберите этот класс в `World Settings → GameMode Override`. В его `Default Pawn Class` назначен [BP_SmoothVRPawn](BP_SmoothVRPawn.md). При собственном GameMode студента можно выбрать тот же класс персонажа вручную.

## Как оформить

Режим игры управляет выбором персонажа. Модели назначаются на игровых объектах.

## Структура

**Родитель** — `BP_XRGameMode`. Ассет в Content Browser — `Content/StudentVR/Movement/BP_StudentVRGameMode`.

В **Class Defaults → Classes → Default Pawn Class** выбран [BP_SmoothVRPawn](BP_SmoothVRPawn.md).

## Проверка в VR

Запустите VR Preview. Проверьте, что игрок появился через Player Start и управляет [BP_SmoothVRPawn](BP_SmoothVRPawn.md).
