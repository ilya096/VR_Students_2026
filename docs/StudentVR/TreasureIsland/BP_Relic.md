# Реликвия — корона · `BP_Relic`

[К справочнику](../README.md) · Остров сокровищ

Корона использует `ItemID` со значением `Crown`. Игрок берёт её и приносит на алтарь.

## Как оформить

Назначьте модель в `Visual`. Подберите размер зоны захвата `Body` под корону.

## Структура

**Родитель** — [BP_HandItem](../Common/BP_HandItem.md). Ассет в Content Browser — `Content/StudentVR/TreasureIsland/BP_Relic`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Crown |

Игровые события наследуются от [BP_HandItem](../Common/BP_HandItem.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Передайте корону алтарю и проверьте его флаг `HasCrown`.
