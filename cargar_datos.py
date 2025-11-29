import os
import django
from datetime import datetime, time, date, timedelta

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'turnos_medicos.settings')
django.setup()

from sistema.models import (
    Usuario, Paciente, Medico, Especialidad, 
    HorarioAtencion, Turno, ConfiguracionSistema
)

def cargar_datos():
    print("🔄 Iniciando carga de datos de prueba...")
    
    # 1. Crear configuración del sistema
    print("\n📋 Creando configuración del sistema...")
    config, created = ConfiguracionSistema.objects.get_or_create(
        pk=1,
        defaults={
            'nombre_consultorio': 'MediTurnos',
            'direccion': 'Av. Corrientes 1234, CABA',
            'telefono': '011-4567-8900',
            'email': 'info@mediturnos.com',
            'horario_apertura': time(7, 0),
            'horario_cierre': time(16, 0),
        }
    )
    print("✅ Configuración creada")
    
    # 2. Crear especialidades
    print("\n🏥 Creando especialidades...")
    especialidades_data = [
        {'nombre': 'Cardiología', 'descripcion': 'Atención del corazón y sistema circulatorio', 'duracion_turno': 30},
        {'nombre': 'Pediatría', 'descripcion': 'Atención médica para niños y adolescentes', 'duracion_turno': 30},
        {'nombre': 'Traumatología', 'descripcion': 'Lesiones del sistema musculoesquelético', 'duracion_turno': 30},
        {'nombre': 'Clínica Médica', 'descripcion': 'Medicina general y preventiva', 'duracion_turno': 30},
        {'nombre': 'Dermatología', 'descripcion': 'Enfermedades de la piel', 'duracion_turno': 30},
    ]
    
    especialidades = {}
    for esp_data in especialidades_data:
        esp, created = Especialidad.objects.get_or_create(
            nombre=esp_data['nombre'],
            defaults=esp_data
        )
        especialidades[esp_data['nombre']] = esp
        print(f"   ✓ {esp_data['nombre']}")
    
    # 3. Crear médicos
    print("\n👨‍⚕️ Creando médicos...")
    medicos_data = [
        {
            'username': 'mgonzalez',
            'password': 'medico123',
            'first_name': 'María',
            'last_name': 'González',
            'email': 'mgonzalez@mediturnos.com',
            'dni': '30123456',
            'telefono': '011-1234-5678',
            'matricula': 'MN12345',
            'especialidades': ['Cardiología', 'Clínica Médica'],
            'biografia': 'Especialista en cardiología con 15 años de experiencia.'
        },
        {
            'username': 'crodriguez',
            'password': 'medico123',
            'first_name': 'Carlos',
            'last_name': 'Rodríguez',
            'email': 'crodriguez@mediturnos.com',
            'dni': '28456789',
            'telefono': '011-2345-6789',
            'matricula': 'MN23456',
            'especialidades': ['Pediatría'],
            'biografia': 'Pediatra con especialización en neonatología.'
        },
        {
            'username': 'jmartinez',
            'password': 'medico123',
            'first_name': 'Juan',
            'last_name': 'Martínez',
            'email': 'jmartinez@mediturnos.com',
            'dni': '32789012',
            'telefono': '011-3456-7890',
            'matricula': 'MN34567',
            'especialidades': ['Traumatología'],
            'biografia': 'Traumatólogo especializado en medicina deportiva.'
        },
        {
            'username': 'alopez',
            'password': 'medico123',
            'first_name': 'Ana',
            'last_name': 'López',
            'email': 'alopez@mediturnos.com',
            'dni': '29234567',
            'telefono': '011-4567-8901',
            'matricula': 'MN45678',
            'especialidades': ['Dermatología'],
            'biografia': 'Dermatóloga con enfoque en dermatología estética.'
        },
        {
            'username': 'rfernandez',
            'password': 'medico123',
            'first_name': 'Roberto',
            'last_name': 'Fernández',
            'email': 'rfernandez@mediturnos.com',
            'dni': '31567890',
            'telefono': '011-5678-9012',
            'matricula': 'MN56789',
            'especialidades': ['Clínica Médica', 'Cardiología'],
            'biografia': 'Médico clínico con especialización en medicina preventiva.'
        },
    ]
    
    medicos_creados = []
    for med_data in medicos_data:
        # Crear usuario
        usuario, created = Usuario.objects.get_or_create(
            username=med_data['username'],
            defaults={
                'first_name': med_data['first_name'],
                'last_name': med_data['last_name'],
                'email': med_data['email'],
                'dni': med_data['dni'],
                'telefono': med_data['telefono'],
                'rol': 'medico'
            }
        )
        if created:
            usuario.set_password(med_data['password'])
            usuario.save()
        
        # Crear perfil de médico
        medico, created = Medico.objects.get_or_create(
            usuario=usuario,
            defaults={
                'matricula': med_data['matricula'],
                'biografia': med_data['biografia'],
                'activo': True
            }
        )
        
        # Asignar especialidades
        for esp_nombre in med_data['especialidades']:
            medico.especialidades.add(especialidades[esp_nombre])
        
        medicos_creados.append(medico)
        print(f"   ✓ Dr/a. {med_data['first_name']} {med_data['last_name']} - {', '.join(med_data['especialidades'])}")
    
    # 4. Crear horarios de atención para los médicos
    print("\n🕐 Creando horarios de atención...")
    for medico in medicos_creados:
        # Lunes a Viernes de 9:00 a 13:00
        for dia in range(5):  # 0=Lunes a 4=Viernes
            HorarioAtencion.objects.get_or_create(
                medico=medico,
                dia_semana=dia,
                hora_inicio=time(9, 0),
                hora_fin=time(13, 0),
                defaults={'activo': True}
            )
        print(f"   ✓ Horarios para {medico}")
    
    # 5. Crear pacientes
    print("\n👨‍👩‍👧‍👦 Creando pacientes de prueba...")
    pacientes_data = [
        {
            'username': 'jperez',
            'password': 'paciente123',
            'first_name': 'Juan',
            'last_name': 'Pérez',
            'email': 'jperez@email.com',
            'dni': '35123456',
            'telefono': '011-9876-5432',
            'fecha_nacimiento': date(1990, 5, 15),
            'obra_social': 'OSDE',
            'numero_afiliado': '123456789'
        },
        {
            'username': 'mfernandez',
            'password': 'paciente123',
            'first_name': 'María',
            'last_name': 'Fernández',
            'email': 'mfernandez@email.com',
            'dni': '36234567',
            'telefono': '011-8765-4321',
            'fecha_nacimiento': date(1985, 8, 20),
            'obra_social': 'Swiss Medical',
            'numero_afiliado': '987654321'
        },
        {
            'username': 'lgarcia',
            'password': 'paciente123',
            'first_name': 'Luis',
            'last_name': 'García',
            'email': 'lgarcia@email.com',
            'dni': '37345678',
            'telefono': '011-7654-3210',
            'fecha_nacimiento': date(1995, 3, 10),
            'obra_social': 'Galeno',
            'numero_afiliado': '456789123'
        },
    ]
    
    pacientes_creados = []
    for pac_data in pacientes_data:
        # Crear usuario
        usuario, created = Usuario.objects.get_or_create(
            username=pac_data['username'],
            defaults={
                'first_name': pac_data['first_name'],
                'last_name': pac_data['last_name'],
                'email': pac_data['email'],
                'dni': pac_data['dni'],
                'telefono': pac_data['telefono'],
                'fecha_nacimiento': pac_data['fecha_nacimiento'],
                'rol': 'paciente'
            }
        )
        if created:
            usuario.set_password(pac_data['password'])
            usuario.save()
        
        # Crear perfil de paciente
        paciente, created = Paciente.objects.get_or_create(
            usuario=usuario,
            defaults={
                'obra_social': pac_data['obra_social'],
                'numero_afiliado': pac_data['numero_afiliado']
            }
        )
        
        pacientes_creados.append(paciente)
        print(f"   ✓ {pac_data['first_name']} {pac_data['last_name']}")
    
    # 6. Crear turnos de ejemplo
    print("\n📅 Creando turnos de ejemplo...")
    hoy = date.today()
    manana = hoy + timedelta(days=1)
    pasado_manana = hoy + timedelta(days=2)
    
    turnos_data = [
        {
            'paciente': pacientes_creados[0],
            'medico': medicos_creados[0],
            'especialidad': especialidades['Cardiología'],
            'fecha': manana,
            'hora': time(9, 0),
            'motivo_consulta': 'Control de rutina',
            'estado': 'pendiente'
        },
        {
            'paciente': pacientes_creados[1],
            'medico': medicos_creados[1],
            'especialidad': especialidades['Pediatría'],
            'fecha': manana,
            'hora': time(10, 0),
            'motivo_consulta': 'Control de crecimiento',
            'estado': 'confirmado'
        },
        {
            'paciente': pacientes_creados[2],
            'medico': medicos_creados[2],
            'especialidad': especialidades['Traumatología'],
            'fecha': pasado_manana,
            'hora': time(9, 30),
            'motivo_consulta': 'Dolor en rodilla',
            'estado': 'pendiente'
        },
    ]
    
    for turno_data in turnos_data:
        turno, created = Turno.objects.get_or_create(
            paciente=turno_data['paciente'],
            medico=turno_data['medico'],
            fecha=turno_data['fecha'],
            hora=turno_data['hora'],
            defaults={
                'especialidad': turno_data['especialidad'],
                'motivo_consulta': turno_data['motivo_consulta'],
                'estado': turno_data['estado']
            }
        )
        if created:
            print(f"   ✓ Turno: {turno_data['paciente'].usuario.get_full_name()} con {turno_data['medico']}")
    
    print("\n" + "="*60)
    print("✅ ¡DATOS DE PRUEBA CARGADOS CORRECTAMENTE!")
    print("="*60)
    print("\n📝 CREDENCIALES DE ACCESO:")
    print("\n🔐 ADMINISTRADOR:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n👨‍⚕️ MÉDICOS (todos con password: medico123):")
    print("   - mgonzalez (Dra. María González - Cardiología)")
    print("   - crodriguez (Dr. Carlos Rodríguez - Pediatría)")
    print("   - jmartinez (Dr. Juan Martínez - Traumatología)")
    print("   - alopez (Dra. Ana López - Dermatología)")
    print("   - rfernandez (Dr. Roberto Fernández - Clínica Médica)")
    print("\n👤 PACIENTES (todos con password: paciente123):")
    print("   - jperez (Juan Pérez)")
    print("   - mfernandez (María Fernández)")
    print("   - lgarcia (Luis García)")
    print("\n" + "="*60)

if __name__ == '__main__':
    cargar_datos()