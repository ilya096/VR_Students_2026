# Настольная лампа · `BP_DeskLamp`

[К справочнику](../README.md) · Нулевая зона

Вариант [BP_LightSwitch](../Common/BP_LightSwitch.md). Курок переключает локальный источник и назначенный в `RoomLight` актор света. Может входить в список источников аномалии.

## Как оформить

Назначьте модель в `Visual`, совместите `Lamp` с плафоном, а `UsePoint` с выключателем.

## Структура

**Родитель** — [BP_LightSwitch](../Common/BP_LightSwitch.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_DeskLamp`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_LightSwitch** — `Lamp`

Игровые события наследуются от [BP_LightSwitch](../Common/BP_LightSwitch.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Дважды используйте лампу и сравните освещение и значение `IsActive`.
