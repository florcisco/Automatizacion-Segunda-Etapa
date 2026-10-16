            )

        except Exception as e:

            cola.put(
                (
                    "error",
                    type(e).__name__,
                    str(e)
                )
            )

    hilo = threading.Thread(
        target=ejecutar,
        daemon=True
    )

    hilo.start()

    def revisar_cola():

        try:

            while True:

                mensaje = cola.get_nowait()

                if mensaje[0] == "progreso":

                    _, etapa, porcentaje, texto = mensaje

                    progreso.actualizar(
                        etapa,
                        porcentaje,
                        texto
                    )

                elif mensaje[0] == "terminado":

                    resultado = mensaje[1]

                    progreso.finalizar(
                        "Proceso terminado correctamente."
                    )

                    messagebox.showinfo(
                        "Proceso terminado",

                        "El archivo fue procesado correctamente.\n\n"

                        f"Alumnos procesados: "
                        f"{resultado['alumnos_procesados']}\n"

                        f"Alumnos libres: "
                        f"{resultado['alumnos_libres']}\n"

                        f"Regulares excedidos en faltas: "
                        f"{resultado['alumnos_excedidos']}\n"

                        f"Alumnos sin notas: "
                        f"{resultado['alumnos_sin_notas']}\n\n"

                        f"Límite de inasistencias: "
                        f"{resultado['limite']}\n\n"

                        "Archivo generado:\n"
                        f"{resultado['archivo_salida']}",

                        parent=progreso.ventana
                    )

                    progreso.ventana.destroy()
                    root.destroy()

                    return

                elif mensaje[0] == "error":

                    _, tipo, detalle = mensaje

                    messagebox.showerror(
                        "Error",

                        "Ocurrió un error durante "
                        "el procesamiento:\n\n"

                        f"{tipo}: {detalle}",

                        parent=progreso.ventana
                    )

                    progreso.ventana.destroy()
                    root.destroy()

                    return

        except queue.Empty:

            pass

        root.after(
            100,
            revisar_cola
        )

    root.after(
        100,
        revisar_cola
    )

    root.mainloop()


# ============================================================
# EJECUTAR
# ============================================================

if __name__ == "__main__":
    main()
