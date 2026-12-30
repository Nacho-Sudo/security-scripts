# Security Scripts

Scripts propios de reconocimiento, escritos mientras aprendía a automatizar las primeras fases de una auditoría. Para entornos legales y autorizados.

## Scripts

| Script | Lenguaje | Qué hace |
|--------|----------|----------|
| `hostDiscovery.sh` | Bash | Descubre hosts activos en una /24 por ping en paralelo |
| `portScan.sh` | Bash | Escaneo de puertos TCP contra una IP usando `/dev/tcp` |
| `scanner.py` | Python | Escaneo TCP SYN con Scapy y multihilo |
| `whichSystem.py` | Python | Estima el SO (Linux/Windows) a partir del TTL de un ping |
| `picoCTF/Challanges/hashcrack.py` | Python | Resolución automatizada de un reto de hashes de picoCTF con pwntools |

## Uso

```bash
./hostDiscovery.sh
./portScan.sh <ip>
python3 scanner.py <ip> <puerto-inicio>-<puerto-fin>
python3 whichSystem.py <ip>
```

## Limitaciones

- Pensados para laboratorio y aprendizaje, no para redes de producción.
- `hostDiscovery.sh` tiene la subred fija en el código; hay que editarla antes de usarlo en otra.
- Sin manejo de errores robusto ni tests.

## Aprendizajes

Estos scripts fueron mi primer acercamiento a traducir una técnica manual (barrido de ping, escaneo de puertos, fingerprinting por TTL) a código. Son la base sobre la que después construí automatizaciones más completas.
