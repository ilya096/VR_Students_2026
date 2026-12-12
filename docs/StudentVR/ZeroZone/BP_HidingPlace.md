# Зона укрытия · `BP_HidingPlace`

[К справочнику](../README.md) · Нулевая зона

Следит за положением головы. При входе и выходе меняет `IsActive` и сообщает `Target`. Укажите аномалию в `Target`, а эту зону в её поле `Hideout`.

## Как оформить

Разместите актор внутри укрытия и подберите `ZoneRadius` и `ZoneHeight` по границам помещения.

## Структура

**Родитель** — [BP_Station](../Common/BP_Station.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_HidingPlace`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Bathroom |
| `WatchPlayer` | вкл. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `PlayerEntered` | Отмечает укрытие как занятое и сообщает аномалии. |
| `PlayerLeft` | Снимает отметку укрытия и сообщает аномалии. |

## Проверка в VR

Войдите в укрытие и выйдите из него. Проверьте `IsActive` в обоих положениях.
