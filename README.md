# Documento de Consultas ORM (Entregable 4)

# 1. Obtener todas las tareas (demuestra .all())

> > > Tarea.objects.all()
> > > <QuerySet [<Tarea: Tarea 1>, <Tarea: Tarea 2>, <Tarea: Tarea 3>]>

# 2. Filtrar tareas por una condición (demuestra .filter())

> > > Tarea.objects.filter(prioridad=1)
> > > <QuerySet [<Tarea: Tarea 3>]>

# 3. Obtener una tarea por su ID (demuestra .get())

> > > Tarea.objects.get(pk=1)
> > > <Tarea: Tarea 1>

# 4. Contar el número total de tareas (demuestra .count())

> > > Tarea.objects.count()
> > > 3
# BackEnd--Ev2
