# Режим стартовой карты · `BP_StartMenuGameMode`

[К справочнику](../README.md) · [Подключение стартового экрана](WBP_StartMenu.md)

Режим выдаёт входящему игроку [BP_StartMenuPawn](BP_StartMenuPawn.md). Он уже выбран в **World Settings → GameMode Override** карты `StudentVR/StartMenu/L_VRStart`. Точка **Player Start** определяет исходное положение игрока.

## Структура

Родитель — `GameModeBase`. В **Class Defaults → Classes → Default Pawn Class** выбран `BP_StartMenuPawn`. Движок создаёт персонажа при входе в уровень. Внешний вид интерфейса и обе кнопки задаются в [WBP_StartMenu](WBP_StartMenu.md).

## Как использовать свою стартовую сцену

Откройте карту-заставку, поставьте **Player Start**, назначьте `BP_StartMenuGameMode` в **GameMode Override** и укажите эту карту как **Game Default Map**. Оставьте свободное место перед точкой появления для панели и лучей. Карту назначения выбирают в **WBP_StartMenu → Class Defaults → Gameplay Map**.

На игровой карте задайте режим своего проекта. Для ходьбы стиком и взаимодействий StudentVR подойдёт [BP_StudentVRGameMode](../Movement/BP_StudentVRGameMode.md).

## Проверка в VR

Запустите стартовую сцену, нажмите «Начать игру» и проверьте, что на игровой карте появились предусмотренные для неё персонаж и управление.
