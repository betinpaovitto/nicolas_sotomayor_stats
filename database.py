"""
Gestion de la base de datos de Nicolas Sotomayor.

Conexion remota con Turso mediante HTTPS.
Operaciones CRUD para el historial de partidos.
"""

import asyncio

import libsql_client
import streamlit as st


def obtener_credenciales():
    """Obtiene las credenciales desde Streamlit Secrets."""

    url = st.secrets["TURSO_DATABASE_URL"]
    token = st.secrets["TURSO_AUTH_TOKEN"]

    # Conexion HTTPS validada en nuestro entorno.
    if url.startswith("libsql://"):
        url = url.replace("libsql://", "https://", 1)

    return url, token


async def crear_tablas():
    """Crea la tabla principal si todavia no existe."""

    url, token = obtener_credenciales()

    async with libsql_client.create_client(
        url=url,
        auth_token=token
    ) as cliente:

        await cliente.execute(
            """
            CREATE TABLE IF NOT EXISTS partidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT NOT NULL,
                equipo TEXT NOT NULL,
                competicion TEXT NOT NULL,
                rival TEXT NOT NULL,
                condicion TEXT NOT NULL
                    CHECK (condicion IN ('Titular', 'Suplente', 'No jugo')),
                minutos INTEGER NOT NULL DEFAULT 0
                    CHECK (minutos BETWEEN 0 AND 120),
                goles INTEGER NOT NULL DEFAULT 0
                    CHECK (goles >= 0),
                asistencias INTEGER NOT NULL DEFAULT 0
                    CHECK (asistencias >= 0),
                observaciones TEXT DEFAULT '',
                creado_en TEXT DEFAULT CURRENT_TIMESTAMP,
                actualizado_en TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


async def registrar_partido(
    fecha,
    equipo,
    competicion,
    rival,
    condicion,
    minutos,
    goles,
    asistencias,
    observaciones
):
    """Registra un nuevo partido en Turso."""

    url, token = obtener_credenciales()

    async with libsql_client.create_client(
        url=url,
        auth_token=token
    ) as cliente:

        await cliente.execute(
            """
            INSERT INTO partidos (
                fecha,
                equipo,
                competicion,
                rival,
                condicion,
                minutos,
                goles,
                asistencias,
                observaciones
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                fecha,
                equipo,
                competicion,
                rival,
                condicion,
                minutos,
                goles,
                asistencias,
                observaciones
            ]
        )


async def obtener_partidos():
    """Consulta todos los partidos registrados."""

    url, token = obtener_credenciales()

    async with libsql_client.create_client(
        url=url,
        auth_token=token
    ) as cliente:

        resultado = await cliente.execute(
            """
            SELECT
                id,
                fecha,
                equipo,
                competicion,
                rival,
                condicion,
                minutos,
                goles,
                asistencias,
                observaciones
            FROM partidos
            ORDER BY fecha DESC, id DESC
            """
        )

        columnas = [columna for columna in resultado.columns]

        return [
            dict(zip(columnas, fila))
            for fila in resultado.rows
        ]


async def actualizar_partido(
    partido_id,
    fecha,
    equipo,
    competicion,
    rival,
    condicion,
    minutos,
    goles,
    asistencias,
    observaciones
):
    """Actualiza un partido existente."""

    url, token = obtener_credenciales()

    async with libsql_client.create_client(
        url=url,
        auth_token=token
    ) as cliente:

        await cliente.execute(
            """
            UPDATE partidos
            SET
                fecha = ?,
                equipo = ?,
                competicion = ?,
                rival = ?,
                condicion = ?,
                minutos = ?,
                goles = ?,
                asistencias = ?,
                observaciones = ?,
                actualizado_en = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            [
                fecha,
                equipo,
                competicion,
                rival,
                condicion,
                minutos,
                goles,
                asistencias,
                observaciones,
                partido_id
            ]
        )


async def eliminar_partido(partido_id):
    """Elimina un partido por su identificador."""

    url, token = obtener_credenciales()

    async with libsql_client.create_client(
        url=url,
        auth_token=token
    ) as cliente:

        await cliente.execute(
            "DELETE FROM partidos WHERE id = ?",
            [partido_id]
        )


if __name__ == "__main__":
    asyncio.run(crear_tablas())
    print("BASE DE DATOS PREPARADA CORRECTAMENTE")