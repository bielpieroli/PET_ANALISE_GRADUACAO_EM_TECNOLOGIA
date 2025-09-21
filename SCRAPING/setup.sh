#!/bin/bash

# Verifica se o Python 3 está instalado
echo -e "\n========================================"
echo "🐍 Verificando se Python está instalado"
echo "========================================"
if ! command -v python3 &> /dev/null; then
    echo -e "❌ Python3 não encontrado. Por favor instale manualmente:"
    echo -e "  Ubuntu/Debian: sudo apt install python3 python3-venv"
    echo -e "  Fedora: sudo dnf install python3"
    echo -e "  Arch: sudo pacman -S python"
    echo -e "  macOS: brew install python"
    echo -e "\nDepois de instalar, execute o script novamente."
    exit 1
else
    echo "✅ Python instalado"
fi

# Verifica se o Chrome/Chromium está instalado
echo -e "\n========================================"
echo "🌐 Verificando o Google Chrome/Chromium"
echo "========================================"
if ! command -v google-chrome &> /dev/null && ! command -v chromium &> /dev/null && ! command -v chrome &> /dev/null; then
    echo -e "❌ Chrome/Chromium não encontrado. Por favor instale manualmente:"
    echo -e "  Ubuntu/Debian: sudo apt install google-chrome-stable"
    echo -e "  Fedora: sudo dnf install google-chrome-stable"
    echo -e "  Arch: sudo pacman -S chromium"
    echo -e "  macOS: brew install --cask google-chrome"
    echo -e "\nDownload também disponível em: https://www.google.com/chrome/"
    exit 1
else
    echo "✅ Chrome/Chromium detectado"
fi

# Verificação se o ChromeDriver está instalado
echo -e "\n========================================"
echo "🔧 Verificando ChromeDriver"
echo "========================================"

# Locais padrão do ChromeDriver
CHROMEDRIVER_PATHS=(
    "/usr/local/bin/chromedriver"
    "/usr/bin/chromedriver"
    "/opt/chromedriver"
    "$HOME/bin/chromedriver"
    "$(find ~/.cache/selenium -name chromedriver -type f -executable 2>/dev/null | head -1)"
)

# Verifica também no PATH global
CHROMEDRIVER_IN_PATH=$(command -v chromedriver 2>/dev/null)

# Combina todos os possíveis locais
ALL_PATHS=("${CHROMEDRIVER_PATHS[@]}")
[[ -n "$CHROMEDRIVER_IN_PATH" ]] && ALL_PATHS+=("$CHROMEDRIVER_IN_PATH")

CHROME_DRIVER_FOUND=""
for path in "${ALL_PATHS[@]}"; do
    if [[ -x "$path" ]]; then
        CHROME_DRIVER_FOUND="$path"
        break
    fi
done

if [[ -z "$CHROME_DRIVER_FOUND" ]]; then
    echo -e "❌ ChromeDriver não encontrado."
    echo -e "👉 Possíveis soluções:"
    echo -e "1. Instale manualmente:"
    echo -e "   wget https://chromedriver.storage.googleapis.com/\$(curl -s https://chromedriver.storage.googleapis.com/LATEST_RELEASE)/chromedriver_linux64.zip"
    echo -e "   unzip chromedriver_linux64.zip"
    echo -e "   sudo mv chromedriver /usr/local/bin/"
    echo -e "   sudo chmod +x /usr/local/bin/chromedriver"
    echo -e "\n2. Ou crie um link simbólico se já tiver instalado em outro local:"
    echo -e "   sudo ln -s /caminho/para/chromedriver /usr/local/bin/chromedriver"
    exit 1
else
    echo "✅ ChromeDriver encontrado em: $CHROME_DRIVER_FOUND"
fi

echo -e "\n========================================"
echo "✅ Concluído o setup!"
echo "========================================"