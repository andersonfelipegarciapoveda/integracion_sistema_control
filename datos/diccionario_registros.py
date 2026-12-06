REGISTRO_MPU = {
    "0x3B": {
        "nombre_registro": "ACCEL_XOUT_H",
        "mascara_bits": 0xFF,
        "frecuencia_muestreo": 1000,
    },
    "0x3D": {
        "nombre_registro": "ACCEL_YOUT_H",
        "mascara_bits": 0xFF,
        "frecuencia_muestreo": 1000,
    },
    "0x6B": {
        "nombre_registro": "PWR_MGMT_1",
        "mascara_bits": 0x40,
        "frecuencia_muestreo": 100,
    },
}


# Aporte de Lina Marcela Usma López (Tarea 3, Escenario 4).
# Mapa de registros del analizador de redes trifásicas Eastron SDM630.
REGISTRO_SDM630 = {
    "0x00": {
        "variable": "Voltaje L1",
        "fase": "L1",
        "formato_dato": "Float32",
        "umbral_alarma": 250.0,
        "unidad": "V",
    },
    "0x06": {
        "variable": "Corriente L1",
        "fase": "L1",
        "formato_dato": "Float32",
        "umbral_alarma": 100.0,
        "unidad": "A",
    },
    "0x46": {
        "variable": "Frecuencia de red",
        "fase": "System",
        "formato_dato": "Float32",
        "umbral_alarma": 52.0,
        "unidad": "Hz",
    },
}

# Nombres que el operario puede escribir en lugar de la dirección.
ALIAS_SDM630 = {
    "voltaje l1": "0x00",
    "voltaje": "0x00",
    "corriente l1": "0x06",
    "corriente": "0x06",
    "frecuencia": "0x46",
    "frecuencia de red": "0x46",
}
