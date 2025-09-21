# Comandos específicos para Windows (CMD)
runWindows:
	@./setup.bat
	@./run.bat

# Comandos para Linux/Git Bash
runLinux:
	@./setup.sh
	@./run.sh

analise:
	python3 ANALYSER/analyzer.py