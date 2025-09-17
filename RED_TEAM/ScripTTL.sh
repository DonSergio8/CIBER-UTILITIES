#!/bin/bash

# Colores para resaltar el resultado
RED='\e[31m'       # Rojo
GREEN='\e[32m'     # Verde
YELLOW='\e[33m'    # Amarillo
BLUE='\e[34m'      # Azul
CYAN='\e[36m'      # Cian
RESET='\e[0m'      # Reset a color normal

# Esperamos el parámetro IP, si este está vacío, se termina el script
if [ -z "$1" ]; then
    echo -e "${RED}Uso: $0 <IP>${RESET}"
    exit 1
fi

# Guardar la IP ingresada
IP="$1"

# Hacer el ping hacia la máquina y capturar el TTL usando awk
ping_result=$(ping -c 1 "$IP" 2>/dev/null)
ttl=$(ping -c 1 "$IP" 2>/dev/null | awk -F 'ttl=' '/ttl=/ {print $2}' | awk '{print $1}')

# Validar si se obtuvo un TTL
if [ -z "$ttl" ]; then
    echo -e "${RED}⚠ No se pudo obtener el TTL de la máquina ${BLUE}($IP)${RESET}"
    exit 2
fi

# Determinar el sistema operativo de la máquina basado en el TTL
echo -e "${CYAN}📡 IP Analizada: ${BLUE}$IP${RESET}"
echo -e "${CYAN}🔍 TTL Detectado: ${YELLOW}$ttl${RESET}"

if [ "$ttl" -eq 128 ]; then
    echo -e "${GREEN}🖥 El sistema operativo probablemente sea Windows.${RESET}"
elif [ "$ttl" -eq 64 ]; then
    echo -e "${GREEN}🐧 El sistema operativo probablemente sea Linux o macOS.${RESET}"
elif [ "$ttl" -eq 255 ]; then
    echo -e "${GREEN}🌐 El sistema operativo probablemente sea el de un router Cisco.${RESET}"
else
    echo -e "${RED}❓ TTL desconocido ($ttl), no se puede determinar el sistema operativo.${RESET}"
fi
