# Parcel Chaos Plus

Ветка `ParcelChaosPlus`, Unreal Engine 5.7.4, Windows. Открывайте [SvKsxaosnapvz.uproject](SvKsxaosnapvz.uproject) из `project/SvKhaos`. В корне этой ветки есть инструкции для другого проекта `MyProject`. У Plus своя карта и старт через предмет на стойке.

[Итоги и история](HANDOFF.md) · [Правила Plus](docs/2026-12-24_parcel-chaos-plus_gd-spec.md) · [Классы сцены](docs/scene-classes.md) · [Покупатели](Customers.md) · [Передача новому оркестратору](START_CHAT.md)

## 1. Получить проект

Нужны Git, Git LFS и UE 5.7 с OpenXR. Если нужная ветка уже открыта, переходите к проверке из корня репозитория. Для чистого запуска используйте отдельную свободную папку. Команды для PowerShell.

```powershell
git lfs version
git clone --branch ParcelChaosPlus --single-branch https://github.com/ilya096/VR_Students_2026.git ParcelChaosPlus-check
Set-Location ParcelChaosPlus-check
git lfs pull --include="project/SvKhaos/**" --exclude=""
```

В существующей копии сначала проверьте локальные изменения. Скачивайте недостающие объекты LFS только в чистую копию проекта. При переносе сохраняйте вместе `Config`, `Content` и файл проекта. Для запуска не требуются каталоги `Saved`, `Intermediate` и архивы разработчика.

```powershell
git status --short --branch
git log -1 --oneline
if ((git branch --show-current) -ne 'ParcelChaosPlus') { throw 'Проверьте рабочую копию' }
$dir = (Resolve-Path '.\project\SvKhaos').Path
$project = (Resolve-Path "$dir\SvKsxaosnapvz.uproject").Path
$bin = 'C:\Program Files\Epic Games\UE_5.7\Engine\Binaries\Win64'
if (!(Test-Path "$bin\UnrealEditor.exe")) { throw 'Уточните путь к установленному UE 5.7' }
if (!(Test-Path "$dir\Content\VRTemplate\VRTemplateMap.umap")) { throw 'Нет VRTemplateMap' }
git lfs ls-files --include="project/SvKhaos/**" | Select-String '^[0-9a-f]+ - '
```

Последняя команда должна дать пустой результат. Строка с минусом означает, что вместо полного ассета остался указатель LFS. Перед запуском проверьте доступ к хранилищу и повторите загрузку. Общая проверка всего монорепозитория отдельно отмечает ранее сохранённые обычные бинарные файлы в `project/MyProject`. Не конвертируйте их в рамках этой игры.

## 2. Проверить без шлема

Из той же сессии PowerShell выполните команды по очереди. Закройте лишние экземпляры этой копии редактора после сохранения правок. Параметр `-NoSaveConfig` отключает сохранение настроек при запуске.

```powershell
$cmd = "$bin\UnrealEditor-Cmd.exe"
$qa = New-Item -ItemType Directory -Force -Path "$dir\Saved\CustomerQA\StageClose"
$common = @('-NoHMD','-unattended','-nosound','-NoP4','-NoSaveConfig','-stdout')
& $cmd $project -run=CompileAllBlueprints -ProjectOnly -nullrhi @common "-abslog=$qa\Compile.log"
if ($LASTEXITCODE) { throw 'Проверьте Compile.log' }
& $cmd $project /Game/VRTemplate/VRTemplateMap -game -benchmark -seconds=4 -fps=60 -dx12 -RenderOffscreen -ResX=1280 -ResY=720 -windowed -NoScreenMessages -NoSplash @common "-abslog=$qa\Game.log"
if ($LASTEXITCODE) { throw 'Проверьте Game.log' }
Select-String -Path "$qa\Compile.log","$qa\Game.log" -Pattern 'Compiling Completed|Game class is|LoadMap\(/Game/VRTemplate/VRTemplateMap\)|: Error: |LogMaterial: Warning:|LogExit: Exiting'
```

Ожидаются ноль ошибок, предупреждений компилятора и незагруженных Blueprint, класс `BP_XRGameMode_C`, загрузка `VRTemplateMap` и штатный выход. Четыре игровые секунды подтверждают запуск карты. Полная смена длится 60 секунд и требует отдельного старта.

## 3. Открыть редактор и пройти смену

1. Подключите шлем и оба контроллера. Для Quest на ПК проверьте подключение Link и активную среду OpenXR. Запустите `& "$bin\UnrealEditor.exe" $project` либо откройте файл проекта двойным щелчком. При восстановлении другой карты выберите **Content → VRTemplate → VRTemplateMap**. Проверьте режим `BP_XRGameMode` и игрока `BP_XRPawn`.
2. В меню **Play** выберите **VR Preview**. Перенесите кувалду `Starter` в зону `OpenOZON`. Начнётся отсчёт 60 с. Первый покупатель появляется через 5 с. В очереди терпение не расходуется.
3. Когда посетитель повернёт телефон к вам и белый экран станет цветным, за 5 с нажмите курок сканера того же цвета. На экране и обоих мини-дисплеях появится знак. За следующие 15 с переместитесь к полке, отпустите курок и нажмите его на этикетке того же цвета с тем же знаком. У полки подходит любой сканер.
4. Убедитесь, что очки начислены один раз. Останьтесь лицом к полке, затем повернитесь к покупателю и дождитесь кивка. Коллега бросает коробку, покупатель уходит с ней. Ошибку или тайм-аут проверяйте на отдельном заказе. За последние 20 с интервал появления сокращается с 5 до 3 с.
5. Дождитесь закрытия. Проверьте уход очереди, блокировку старых целей и неизменность результата. Вынесите кувалду из зоны и внесите снова. В новой смене очки и серии сброшены. [Подробная проверка обеих рук и граничных случаев](Customers.md#проверка-в-vr-preview).

Если VR Preview недоступен, запишите состояние OpenXR и текст ошибки. Не засчитывайте запуск без шлема как физическое прохождение. Журнал обычного редактора находится в `Saved/Logs/SvKsxaosnapvz.log`. Для подробного вывода стартовых тестов при следующем запуске добавьте `'-LogCmds=LogAutomationTest VeryVerbose'`. Проверьте `FStructuredLogFormatTest: Success`, результат Map Check и сообщения материалов после загрузки уровня.
