#define AppName "Galua Lab"
#define AppVersion "1.0.0"
#define AppExe "GaluaLab.exe"

[Setup]
AppId={{A1C69A5E-9F2B-4BE9-AC51-667DA14FE329}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Galua Lab
DefaultDirName={autopf}\Galua Lab
DefaultGroupName={#AppName}
UninstallDisplayIcon={app}\{#AppExe}
SetupIconFile=..\app.ico
OutputDir=..\setup
OutputBaseFilename=GaluaLab-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
PrivilegesRequiredOverridesAllowed=commandline
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Messages]
SetupAppTitle=O‘rnatish
SetupWindowTitle=O‘rnatish - %1
UninstallAppTitle=O‘chirish
UninstallAppFullTitle=%1 dasturini o‘chirish
ButtonBack=< Orqaga
ButtonNext=Keyingi >
ButtonInstall=O‘rnatish
ButtonCancel=Bekor qilish
ButtonFinish=Tayyor
ButtonBrowse=Tanlash...
ButtonWizardBrowse=Tanlash...
ClickNext=Davom etish uchun Keyingi tugmasini bosing.
WelcomeLabel1=[name] o‘rnatish dasturiga xush kelibsiz
WelcomeLabel2=Bu dastur kompyuteringizga [name/ver] ilovasini o‘rnatadi.%n%nDavom etishdan avval boshqa ilovalarni yoping.
WizardSelectDir=O‘rnatish papkasi
SelectDirDesc=[name] qayerga o‘rnatilsin?
SelectDirLabel3=Dastur quyidagi papkaga o‘rnatiladi.
SelectDirBrowseLabel=Davom etish uchun Keyingi tugmasini bosing. Boshqa papkani tanlash uchun Tanlash tugmasini bosing.
WizardSelectTasks=Qo‘shimcha vazifalar
SelectTasksDesc=Qaysi qo‘shimcha vazifalar bajarilsin?
SelectTasksLabel2=Kerakli vazifalarni tanlab, Keyingi tugmasini bosing.
WizardReady=O‘rnatishga tayyor
ReadyLabel1=[name] dasturini o‘rnatishga tayyor.
ReadyLabel2a=O‘rnatishni boshlash uchun O‘rnatish tugmasini bosing.
ReadyLabel2b=O‘rnatishni boshlash uchun O‘rnatish tugmasini bosing.
ReadyMemoDir=O‘rnatish papkasi:
ReadyMemoGroup=Boshlash menyusi:
ReadyMemoTasks=Qo‘shimcha vazifalar:
WizardPreparing=O‘rnatishga tayyorlanmoqda
PreparingDesc=[name] dasturini o‘rnatishga tayyorlanmoqda.
WizardInstalling=O‘rnatilmoqda
InstallingLabel=[name] o‘rnatilmoqda. Iltimos, kuting.
FinishedHeadingLabel=[name] o‘rnatildi
FinishedLabelNoIcons=[name] kompyuteringizga o‘rnatildi.
FinishedLabel=[name] kompyuteringizga o‘rnatildi. Uni Boshlash menyusidan ochishingiz mumkin.
ClickFinish=O‘rnatish dasturini yopish uchun Tayyor tugmasini bosing.
StatusCreateDirs=Papkalar yaratilmoqda...
StatusExtractFiles=Fayllar joylashtirilmoqda...
StatusCreateIcons=Yorliqlar yaratilmoqda...
StatusCreateRegistryEntries=Ro‘yxatga olinmoqda...
StatusSavingUninstall=O‘chirish ma’lumotlari saqlanmoqda...
StatusRunProgram=O‘rnatish yakunlanmoqda...

[Tasks]
Name: "desktopicon"; Description: "Ish stolida yorliq yaratish"; GroupDescription: "Qo‘shimcha yorliqlar:"; Flags: unchecked

[Files]
Source: "..\dist\GaluaLab\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{#AppName} dasturini ishga tushirish"; Flags: nowait postinstall skipifsilent
