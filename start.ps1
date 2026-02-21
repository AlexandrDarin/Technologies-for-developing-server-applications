Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "🚀 ЗАПУСК FASTAPI ПРИЛОЖЕНИЯ (Практическая работа №2)" -ForegroundColor Green
Write-Host "===============================================" -ForegroundColor Cyan

if (-not (Test-Path "todo_api/app/main.py")) {
    Write-Host "❌ Ошибка: файл todo_api/app/main.py не найден!" -ForegroundColor Red
    Write-Host "📁 Текущая директория: $(Get-Location)" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Найдено приложение: todo_api.app.main:app" -ForegroundColor Green
Write-Host ""
Write-Host "📡 Сервер будет доступен по адресу: http://localhost:8000" -ForegroundColor Yellow
Write-Host "📚 Документация Swagger: http://localhost:8000/docs" -ForegroundColor Blue
Write-Host "📚 Документация ReDoc: http://localhost:8000/redoc" -ForegroundColor Blue
Write-Host "📊 Статистика: http://localhost:8000/tasks/stats" -ForegroundColor Magenta
Write-Host ""
Write-Host "📝 Для остановки нажмите Ctrl+C" -ForegroundColor Gray
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

Set-Location -Path "todo_api"
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000