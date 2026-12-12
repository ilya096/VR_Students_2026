# Фотография · `BP_Photo`

[К справочнику](../README.md) · Нулевая зона

Читаемый предмет с `ItemID` равным `Photo`. Курок открывает увеличенное изображение, отпускание убирает страницу.

## Как оформить

Назначьте текстуру фотографии в `Image`, модель карточки в `Visual`, подпись в `DisplayText`.

## Структура

**Родитель** — [BP_Readable](../Common/BP_Readable.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_Photo`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`
- **BP_Readable** — `Page`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Photo |

Игровые события наследуются от [BP_Readable](../Common/BP_Readable.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Проверьте размер и ориентацию увеличенной фотографии в руке.
