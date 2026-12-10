class GerenciadorTarefas:
    """Gerencia uma lista simples de tarefas em memória."""

    def __init__(self):
        self._tarefas = []

    def adicionar(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome da tarefa não pode ficar vazio.")

        tarefa = {
            "id": len(self._tarefas) + 1,
            "nome": nome.strip(),
            "concluida": False,
        }
        self._tarefas.append(tarefa)
        return tarefa

    def listar(self):
        """Retorna uma cópia da lista para evitar alterações externas."""
        return [tarefa.copy() for tarefa in self._tarefas]
