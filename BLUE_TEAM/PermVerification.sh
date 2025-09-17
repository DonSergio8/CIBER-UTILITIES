#!/bin/bash

# Colores
verde="\e[32m"
rojo="\e[31m"
amarillo="\e[33m"
reset="\e[0m"

# Archivos a verificar y sus valores esperados (permiso:propietario:grupo)
declare -A archivos=(
    ["/etc/passwd"]="644:root:root"
    ["/etc/shadow"]="640:root:shadow"
    ["/etc/group"]="644:root:root"
    ["/etc/gshadow"]="640:root:shadow"
    ["/etc/ssh/sshd_config"]="600:root:root"
)

echo -e "${amarillo}🔐 Verificación de permisos y propietarios de archivos críticos${reset}"
echo "-----------------------------------------------------"

for archivo in "${!archivos[@]}"; do
    if [ -e "$archivo" ]; then
        # Extraer datos actuales
        permisos_actuales=$(stat -c "%a" "$archivo")
        propietario_actual=$(stat -c "%U:%G" "$archivo")

        # Extraer datos esperados
        esperado="${archivos[$archivo]}"
        permisos_esperados=$(echo "$esperado" | cut -d: -f1)
        propietario_esperado=$(echo "$esperado" | cut -d: -f2-)

        # Mostrar resultados
        echo -e "📄 Archivo: $archivo"
        echo -e "   🔍 Permisos:     ${permisos_actuales} (esperado: ${permisos_esperados})"
        echo -e "   🔍 Propietario:  ${propietario_actual} (esperado: ${propietario_esperado})"

        # Verificar diferencias
        if [[ "$permisos_actuales" != "$permisos_esperados" ]]; then
            echo -e "   ${rojo}❌ Permisos incorrectos${reset}"
        else
            echo -e "   ${verde}✔️ Permisos correctos${reset}"
        fi

        if [[ "$propietario_actual" != "$propietario_esperado" ]]; then
            echo -e "   ${rojo}❌ Propietario incorrecto${reset}"
        else
            echo -e "   ${verde}✔️ Propietario correcto${reset}"
        fi

        echo ""
    else
        echo -e "${rojo}⚠️  El archivo $archivo no existe.${reset}"
        echo ""
    fi
done

echo -e "${amarillo}✅ Verificación finalizada. No se han hecho cambios.${reset}"
