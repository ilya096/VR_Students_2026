# Кнопка выбора у котла · `BP_CauldronOption`

[К справочнику](../README.md) · Ингредиенты, корзина и котёл

Создайте два экземпляра. Одному задайте `ItemID = Craft`, другому `Drink`. У обоих укажите тот же [BP_CauldronVR](BP_CauldronVR.md) в `Target`.

## Как оформить

Оформите кнопки через `Visual` и поставьте `UsePoint` на лицевой стороне.

## Структура

**Родитель** — [BP_Station](../Common/BP_Station.md). Ассет в Content Browser — `Content/StudentVR/Debt/BP_CauldronOption`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Craft |
| `CanHandUse` | вкл. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `Use` | Передаёт котлу выбранный ItemID. |

## Проверка в VR

Откройте меню и нажмите обе кнопки по очереди. Проверьте крафт и употребление отдельно.
