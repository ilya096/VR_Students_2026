# Кнопка предохранителя · `BP_FuseButton`

[К справочнику](../README.md) · Нулевая зона

Задайте `ItemID` и укажите [BP_FusePanel](BP_FusePanel.md) в `Target`. Для стандартного кода нужны три экземпляра с ID A, B и C.

## Как оформить

Назначьте модель кнопки в `Visual`, вынесите `UsePoint` на доступную поверхность каждой кнопки.

## Структура

**Родитель** — [BP_Station](../Common/BP_Station.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_FuseButton`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | A |
| `CanHandUse` | вкл. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `Use` | Передаёт щитку ID нажатого предохранителя. |

## Проверка в VR

Нажмите одну кнопку и проверьте, какой ID получил щиток.
