# Реликвия — ожерелье · `BP_Necklace`

[К справочнику](../README.md) · Остров сокровищ

Вариант [BP_Relic](BP_Relic.md) с `ItemID` равным `Necklace`. Порядок передачи трёх разных реликвий произвольный.

## Как оформить

Назначьте модель ожерелья в `Visual`. Проверьте размер предмета в руке.

## Структура

**Родитель** — [BP_Relic](BP_Relic.md). Ассет в Content Browser — `Content/StudentVR/TreasureIsland/BP_Necklace`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Necklace |

Игровые события наследуются от [BP_Relic](BP_Relic.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Передайте ожерелье и проверьте флаг алтаря `HasNecklace`.
