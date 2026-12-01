@echo off
REM Tum sahte programlar icin IMZASIZ .exe uretir ve %TEMP%\tv_sim klasorune koyar.
pip install pyinstaller
mkdir "%TEMP%\tv_sim" 2>nul
for %%N in (sahte_miner sahte_spyware sahte_fidye sahte_arkakapi sahte_botnet sahte_normal) do (
  pyinstaller --onefile --name %%N %%N.py
  copy /Y dist\%%N.exe "%TEMP%\tv_sim\"
)
echo.
echo Hazir: %TEMP%\tv_sim
echo Arayuzden test: python arayuz.py  (Tumunu test et)
