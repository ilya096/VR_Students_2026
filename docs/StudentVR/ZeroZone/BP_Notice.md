# Объявление · `BP_Notice`

[К справочнику](../README.md) · Нулевая зона

Вариант читаемого предмета с `ItemID` равным `Notice`. Удобен для собственного плаката с увеличенной страницей.

## Как оформить

Назначьте модель листовки в `Visual`, надпись в `DisplayText` и текстуру страницы в `Image`.

## Структура

**Родитель** — [BP_Readable](../Common/BP_Readable.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_Notice`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`
- **BP_Readable** — `Page`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Notice |

Игровые события наследуются от [BP_Readable](../Common/BP_Readable.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Снимите объявление, откройте страницу курком и отпустите.
