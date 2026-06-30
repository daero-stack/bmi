@echo off
chcp 65001 > nul
echo BMI 계산기 .exe 빌드 시작...
echo.

pyinstaller bmi.spec --clean --noconfirm

echo.
if exist "dist\BMI계산기.exe" (
    echo [완료] dist\BMI계산기.exe 생성 성공!
) else (
    echo [오류] 빌드 실패. 위 메시지를 확인하세요.
)
pause
