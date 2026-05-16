import pymysql
from langchain_community.llms import Ollama
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

class DBInspectorAgent:
    def __init__(self, db_url, db_user, db_password, db_name, model_name="mistral"):
        self.db_config = {
            "host": db_url,
            "user": db_user,
            "password": db_password,
            "database": db_name,
            "cursorclass": pymysql.cursors.DictCursor
        }
        # Initialisation du LLM local
        self.llm = Ollama(model=model_name, temperature=0)
        self.agent_executor = self._setup_agent()

    def _get_table_ddl(self, table_name: str) -> str:
        """Outil Python standard pour extraire la DDL d'une table spécifique."""
        try:
            connection = pymysql.connect(**self.db_config)
            with connection.cursor() as cursor:
                # Requête sécurisée pour obtenir le CREATE TABLE
                cursor.execute(f"SHOW CREATE TABLE `{table_name}`")
                result = cursor.fetchone()
                return result['Create Table']
        except Exception as e:
            return f"Erreur lors de la récupération de la DDL pour {table_name}: {str(e)}"
        finally:
            if 'connection' in locals() and connection.open:
                connection.close()

    def _setup_agent(self):
        # Définition de l'outil que le LLM pourra utiliser
        tools = [
            Tool(
                name="get_table_ddl",
                func=self._get_table_ddl,
                description="Utile pour obtenir la structure DDL (CREATE TABLE) d'une table spécifique. Prend le nom de la table en paramètre."
            )
        ]

        # Prompt system strict pour guider l'agent (Pattern ReAct : Reason + Act)
        template = """Tu es un expert en base de données. Tu as accès aux outils suivants :

        {tools}

        Pour utiliser un outil, utilise STRICTEMENT le format suivant :
        Thought: Do I need to use a tool? Yes
        Action: the action to take, should be one of [{tool_names}]
        Action Input: the input to the action
        Observation: the result of the action

        Quand tu as la réponse finale ou si tu ne trouves pas la table, utilise le format :
        Thought: Do I need to use a tool? No
        Final Answer: [Ta réponse ici avec la DDL complète ou le message d'erreur]

        Question: {input}
        {agent_scratchpad}"""

        prompt = PromptTemplate.from_template(template)
        
        # Création de l'agent de type ReAct
        agent = create_react_agent(self.llm, tools, prompt)
        return AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)

    def ask(self, query: str):
        """Point d'entrée pour interagir avec l'agent."""
        return self.agent_executor.invoke({"input": query})

# --- Zone de Test ---
if __name__ == "__main__":
    # Remplacer par vos accès de test réels (locaux ou VPS)
    URL_DB = "localhost"
    USER = "root"
    PASSWORD = "password"
    DB_NAME = "openmrs"

    print("[IA] Initialisation de l'agent d'inspection...")
    agent = DBInspectorAgent(URL_DB, USER, PASSWORD, DB_NAME)
    
    # Exemple de requête de l'utilisateur
    question = "Donne-moi la DDL complète de la table 'patient' ou 'encounter' pour comprendre sa structure."
    response = agent.ask(question)
    
    print("\n[IA] Résultat Final :")
    print(response['output'])