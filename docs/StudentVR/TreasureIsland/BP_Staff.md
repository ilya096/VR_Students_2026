# Реликвия — посох · `BP_Staff`

[К справочнику](../README.md) · Остров сокровищ

Вариант [BP_Relic](BP_Relic.md) с `ItemID` равным `Staff`. Алтарь ведёт для посоха отдельный флаг.

## Как оформить

Назначьте модель посоха в `Visual` и сместите её относительно зоны захвата к рукояти.

## Структура

**Родитель** — [BP_Relic](BP_Relic.md). Ассет в Content Browser — `Content/StudentVR/TreasureIsland/BP_Staff`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Staff |

Игровые события наследуются от [BP_Relic](BP_Relic.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Передайте посох первым из трёх предметов и проверьте `HasStaff`.
