# Физическая кружка · `BP_Cup`

[К справочнику](../README.md) · Нулевая зона

Наследует захват, физику и обратную связь при столкновении у [BP_PhysicsProp](../Common/BP_PhysicsProp.md). Отличается идентификатором `Cup`.

## Как оформить

Назначьте модель кружки в `Visual`, звук столкновения в `Feedback`. Подберите радиус `Body` под размер предмета.

## Структура

**Родитель** — [BP_PhysicsProp](../Common/BP_PhysicsProp.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_Cup`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Cup |

Игровые события наследуются от [BP_PhysicsProp](../Common/BP_PhysicsProp.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Поднимите кружку и уроните на поверхность с коллизией.
