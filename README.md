##  Chatbot IA Générative (AWS Bedrock & Lambda)

![Architecture chatbot](img/chatbot_architecture.png)


## Description du projet

Ce rpojet consisite a decelopper un chatbot generatif utilisant AWS Bedrock. Plusieurs outils ont ete utilise:

Postman: Sert à tester les requêtes HTTP (GET, POST…) envoyées à l'API 

API gateway: 

    - Expose une API RESTful publique pour ton chatbot.
    - Reçoit les requêtes des utilisateurs 
    - Transmet ces requêtes à ta fonction Lambda.

AWS Lamda:

    - reçoit la requête d’API Gateway,
    - appelle AWS Bedrock via le SDK,
    - traite la réponse,
    - renvoie un résultat à l’utilisateur.
    - Aucun serveur à gérer : Lambda démarre automatiquement.

AWS Bedorck:
    Plateforme où  pour appeler des modèles LLM (Claude, Mistral, Llama, Amazon Titan…).

IAM Role : defini les autorisations pour l utilisateur









