# digital_hunter
# Data Engineering Final Test
# Yoseph Rechdiner
# 213507742

## Puropse

The Puropse of the project is to demonstrate data pipline.

---

## Projuct structure

The project is devided into 4 main services.
Each service run independently inside a docker container and has its own requirements.

Shared directory is also a big part of the project, instead of writing similar code a lot of times, all services use the same code.

Ingestion-serive[students_part_1] which is responsible for ingesting some given data into 3 main kafka topics.
Intel-service which is responsible for recieving intel data executing some calculation and also saving to inte_collection.
Attack-service which is responsible for recieving attack data updates relevant fields in intel_collection and also saving to mongo as attack_collection.
Damage-service which is responsible for recieving damage data updates relevant fields in intel_collection and also saving to mongo as damage_collection.

First when I started the project I tried to make one service that responsible all data pipeline,
But then I decided to devide the project into 4 services each one will have its own ServiceManager class that will handle all the logic, because listennig to 3 topics
and handling all of the logics for each of them is way to much responsibility for one service.

And also, in the instructions it clearly says that data that comes through attack and damage topics
was generated only for entity_id that already sent through intel topic, so we dont have to deal with some logical problems.

---

## Ingestion-serive

Contains given simulator.py which is a given file.
I added Dockerfile in order for the service run independently inside a docker container.

---

## Intel-service

dirs:
- app: contains source files.
        main.py: contains all intance initialzation including such as config variables, kafka producer and consumer, mongo manager, and also service manager. 
        service_manager.py: contains all service logic.
        havesine.py: given files that calculate distance between 2 intels.
- Dockerfile
- requirements.txt

---

## Attack-service

dirs:
- app: contains source files.
        main.py: contains all intance initialzation including such as config variables, kafka producer and consumer, mongo manager, and also service manager. 
        service_manager.py: contains all service logic.
- Dockerfile
- requirements.txt

---

## Damage-service

dirs:
- app: contains source files.
        main.py: contains all intance initialzation including such as config variables, kafka producer and consumer, mongo manager, and also service manager. 
        service_manager.py: contains all service logic.
- Dockerfile
- requirements.txt

---

Note: All three services has similar stracture, thanks to shared dir that containts all code that every service needs.