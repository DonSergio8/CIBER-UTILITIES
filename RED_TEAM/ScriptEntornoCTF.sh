#!/bin/bash

# Colores para estilo
verde="\e[32m"
rojo="\e[31m"
amarillo="\e[33m"
azul="\e[34m"
reset="\e[0m"

# Encabezado
clear
echo -e "${azul}=========================================="
echo -e "     🛠️  Script de creación de carpetas"
echo -e "==========================================${reset}"

# Solicitar el nombre del directorio principal
echo -ne "${amarillo}Introduce el nombre del directorio a crear: ${reset}"
read nombre_directorio

# Verificar si el directorio ya existe
if [ -d "$nombre_directorio" ]; then
    echo -e "${rojo}⚠️  El directorio '$nombre_directorio' ya existe.${reset}"
else
    mkdir "$nombre_directorio"
    echo -e "${verde}✅ Directorio '$nombre_directorio' creado exitosamente.${reset}"
fi

# Línea divisoria
echo -e "${azul}------------------------------------------${reset}"
echo -e "${amarillo}📁 Creando estructura de subdirectorios...${reset}"

# Crear subdirectorios
mkdir -p "$nombre_directorio/Escaneos" "$nombre_directorio/Scripts_Exploits"

# Confirmación final
echo -e "${verde}✅ Subdirectorios 'Escaneos' y 'Scripts_Exploits' creados en '$nombre_directorio'.${reset}"
echo -e "${azul}==========================================${reset}"
