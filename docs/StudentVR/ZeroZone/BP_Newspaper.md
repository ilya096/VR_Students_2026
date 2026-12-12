# Газета · `BP_Newspaper`

[К справочнику](../README.md) · Нулевая зона

Читаемый предмет с `ItemID` равным `Newspaper`. Возьмите газету и нажмите курок, чтобы рассмотреть статью.

## Как оформить

Назначьте сложенную газету в `Visual`, текст статьи в `DisplayText`, а текстуру страницы (Texture2D) в `Image`.

## Структура

**Родитель** — [BP_Readable](../Common/BP_Readable.md). Ассет в Content Browser — `Content/StudentVR/ZeroZone/BP_Newspaper`.

Унаследованные компоненты доступны в панели **Components**.

- **BP_VRObject** — `Body`, `UsePoint`, `Visual`, `Feedback`, `Caption`
- **BP_HandItem** — `Grip`
- **BP_Readable** — `Page`

## Параметры

| Унаследованное поле | Значение этого класса |
| --- | --- |
| `ItemID` | Newspaper |

Игровые события наследуются от [BP_Readable](../Common/BP_Readable.md). Откройте родительский Blueprint, чтобы проследить цепочку узлов.

## Проверка в VR

Возьмите газету, раскройте страницу курком и отпустите предмет.
