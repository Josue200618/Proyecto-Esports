import os
import django

# Configuracion del entorno Django para acceder a los modelos y base de datos
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "esports.settings")
django.setup()

from api.models import Plataforma, Juego, Equipo, Usuario, Consola

def run_tests():
    print("--- INICIANDO SCRIPT DE PRUEBA DE MODELOS E-SPORTS ---")
    
    # 1. Crear Plataforma
    plt, created = Plataforma.objects.get_or_create(codigo_unico='TEST-PLT-1', defaults={'nombre': 'Test Console', 'marca': 'Test'})
    print(f"Plataforma cargada: {plt.nombre}")
    
    # 2. Crear Juego
    juego, created = Juego.objects.get_or_create(
        codigo_unico='TEST-JGO-1', 
        defaults={
            'nombre': 'Test Game', 'calificacion_esrb': 'E', 'estudio_desarrollador': 'Test Dev', 
            'numero_jugadores': 2, 'tipo': 'Digital', 'existencias': 10
        }
    )
    juego.plataformas_disponibles.add(plt)
    print(f"Juego cargado: {juego.nombre}. Existencias iniciales: {juego.existencias}")
    
    # Probar metodo registrar_existencia()
    juego.registrar_existencia()
    print(f"Metodo registrar_existencia() llamado. Nuevas existencias: {juego.existencias}")
    
    # 3. Crear Equipo
    equipo, created = Equipo.objects.get_or_create(codigo_unico='TEST-EQP-1', defaults={'nombre': 'Test Team 1', 'juego': juego})
    print(f"Equipo cargado: {equipo.nombre}. Nivel inicial: {equipo.nivel}")
    
    # 4. Crear Usuario (Atleta) y asociarlo
    atleta, created = Usuario.objects.get_or_create(
        codigo_unico='TEST-USR-1',
        numero_documento='99999',
        defaults={
            'tipo_documento': 'CC', 'nombre_completo': 'Test Atleta', 'tipo_usuario': 'Atleta', 'password_hash': '00000', 'puntos_totales': 350
        }
    )
    equipo.asignar_atleta(atleta)
    print(f"Atleta '{atleta.nombre_completo}' asignado al equipo '{equipo.nombre}' con {atleta.puntos_totales} puntos totales.")
    
    # Probar metodo calcular_nivel()
    equipo.calcular_nivel()
    print(f"Metodo calcular_nivel() llamado. Nuevo nivel del equipo: {equipo.nivel}")
    
    # 5. Probar Consola
    consola, created = Consola.objects.get_or_create(codigo_unico='TEST-CNS-1', defaults={'numero_serie': 'SN-0000', 'nombre': 'Consola Test 1', 'cantidad': 1})
    print(f"Consola '{consola.nombre}' con {consola.cantidad} existencias.")
    
    consola.registrar_entrada()
    print(f"Metodo registrar_entrada() llamado. Consolada cantidad: {consola.cantidad}")
    
    consola.registrar_salida()
    print(f"Metodo registrar_salida() llamado. Consolada cantidad: {consola.cantidad}")
    
    print("--- PRUEBAS FINALIZADAS CON EXITO ---")

if __name__ == '__main__':
    try:
        run_tests()
    except Exception as e:
        print(f"Error o posible conflicto con base de datos real (si no está disponible localmente): {e}")
