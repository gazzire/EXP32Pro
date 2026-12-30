# EXP32Pro

Especialista em ESP32, livre, para agentes de código. Todos os modelos, do ESP32 ao ESP32-P4.

[Read in English](README.md)

## O que vem dentro
- Regras de trabalho: copiar antes de gravar, provar antes de dizer que funciona.
- Dados dos nove modelos.
- Cópia da memória, leitor da tabela de partições e guia de engenharia reversa.
- Verificação de senhas escritas no código.
- Programa para descobrir botões e fichas de placas.

## Automação da casa
Programas prontos que avisam no Telegram: [receitas](skills/esp32pro/automation/README.md) (em inglês).
- [Falta de energia](skills/esp32pro/automation/power_outage/README.md): quando caiu e por quanto tempo.
- [Porta da geladeira](skills/esp32pro/automation/fridge_door/README.md): porta esquecida aberta.
- [Temperatura do freezer](skills/esp32pro/automation/freezer_temperature/README.md): quente por tempo demais.
- [Vazamento](skills/esp32pro/automation/water_leak/README.md): água no chão.
- [Caixa d'água](skills/esp32pro/automation/water_tank/README.md): quase vazia ou cheia.

## Instalar (Claude Code)
```
git clone https://github.com/gazzire/EXP32Pro
```
Copie `skills/esp32pro` para `~/.claude/skills/` e digite `/esp32pro`.

## Cinco exemplos
1. `/esp32pro faça uma cópia do programa da minha placa`
2. `/esp32pro qual modelo serve para um projeto com câmera?`
3. `/esp32pro descubra os pinos dos meus botões`
4. `/esp32pro o que tem dentro desta cópia de firmware?`
5. `/esp32pro confira se há senhas no meu programa antes de publicar`

## Testes
```
python -m unittest discover -s tests
```
Licença MIT.
