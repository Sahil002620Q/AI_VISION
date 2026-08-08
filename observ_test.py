from observer.observer import Observer

observer = Observer()

print(observer.changed("Person entered"))

print(observer.changed("Person entered"))

print(observer.changed("Chair moved"))