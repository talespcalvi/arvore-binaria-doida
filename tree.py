import collections

class Node:
    """
    Classe para representar um nó em uma árvore binária.
    """
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    """
    Classe para representar a Árvore Binária e suas operações.
    """
    def __init__(self):
        self.root = None

    def insert_level_order(self, data):
        """
        Insere um novo nó na árvore em ordem de nível, usando uma fila
        para encontrar o primeiro espaço disponível da esquerda para a direita.
        """
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
            return

        # Usamos um deque como uma fila para eficiência
        queue = collections.deque([self.root])
        while queue:
            current_node = queue.popleft()
            
            # Verifica se há espaço no filho esquerdo
            if current_node.left is None:
                current_node.left = new_node
                return
            else:
                queue.append(current_node.left)

            # Verifica se há espaço no filho direito
            if current_node.right is None:
                current_node.right = new_node
                return
            else:
                queue.append(current_node.right)

    def inorder(self, node):
        """
        Percorre a árvore em-ordem (Esquerda, Raiz, Direita).
        Retorna uma lista com os valores dos nós.
        """
        if node:
            yield from self.inorder(node.left)
            yield node.data
            yield from self.inorder(node.right)

    def preorder(self, node):
        """
        Percorre a árvore em pré-ordem (Raiz, Esquerda, Direita).
        Retorna uma lista com os valores dos nós.
        """
        if node:
            yield node.data
            yield from self.preorder(node.left)
            yield from self.preorder(node.right)

    def postorder(self, node):
        """
        Percorre a árvore em pós-ordem (Esquerda, Direita, Raiz).
        Retorna uma lista com os valores dos nós.
        """
        if node:
            yield from self.postorder(node.left)
            yield from self.postorder(node.right)
            yield node.data

    def level_order(self):
        """
        Percorre a árvore em ordem de nível (largura).
        Retorna uma lista com os valores dos nós.
        """
        if not self.root:
            return []
        
        result = []
        queue = collections.deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    # --- Métodos de Classificação ---

    def _depth(self, node):
        """Função auxiliar para calcular a profundidade/altura de um nó."""
        if node is None:
            return 0
        return 1 + max(self._depth(node.left), self._depth(node.right))

    def _count_nodes(self, node):
        """Função auxiliar para contar o número total de nós."""
        if node is None:
            return 0
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)

    def is_perfect(self):
        """
        Retorna True se a árvore for perfeita.
        Uma árvore é perfeita se todos os nós internos têm dois filhos e
        todas as folhas estão no mesmo nível.
        A fórmula é: número de nós = 2^altura - 1.
        """
        if not self.root:
            return True # Uma árvore vazia é considerada perfeita.
            
        depth = self._depth(self.root)
        node_count = self._count_nodes(self.root)
        
        return node_count == (2**depth - 1)

    def is_complete(self):
        """
        Retorna True se a árvore for completa.
        Uma árvore binária é completa se todos os níveis, exceto possivelmente o último,
        estão completamente preenchidos, e todos os nós no último nível estão
        o mais à esquerda possível.
        """
        if not self.root:
            return True

        queue = collections.deque([self.root])
        # Flag para marcar quando encontramos o primeiro nó nulo
        end_of_nodes_reached = False
        
        while queue:
            node = queue.popleft()
            
            if node is None:
                end_of_nodes_reached = True
            else:
                # Se já encontramos um nó nulo antes, e agora encontramos um nó real,
                # a árvore não é completa.
                if end_of_nodes_reached:
                    return False
                queue.append(node.left)
                queue.append(node.right)
        return True

    def _is_regular_recursive(self, node):
        """Função auxiliar para verificar se a árvore é regular (cheia)."""
        if node is None:
            return True
        # Se for uma folha
        if node.left is None and node.right is None:
            return True
        # Se tiver dois filhos, checar recursivamente
        if node.left is not None and node.right is not None:
            return self._is_regular_recursive(node.left) and self._is_regular_recursive(node.right)
        # Se tiver apenas um filho, não é regular
        return False
        
    def is_regular(self):
        """
        Retorna True se todos os nós tiverem 0 ou 2 filhos.
        Também conhecida como árvore binária cheia ou própria.
        """
        return self._is_regular_recursive(self.root)
    
    def _check_balance(self, node):
        """
        Função auxiliar que retorna um par: (é_balanceada, altura).
        É mais eficiente pois calcula a altura e verifica o balanceamento de uma só vez.
        """
        if node is None:
            return (True, 0)

        is_left_balanced, left_height = self._check_balance(node.left)
        if not is_left_balanced:
            return (False, 0)

        is_right_balanced, right_height = self._check_balance(node.right)
        if not is_right_balanced:
            return (False, 0)
        
        # Verifica a condição de balanceamento no nó atual
        if abs(left_height - right_height) > 1:
            return (False, 0)
        
        # Se passou em todas as verificações, retorna True e a altura do nó atual
        return (True, 1 + max(left_height, right_height))

    def is_balanced(self):
        """
        Retorna True se a árvore for balanceada (AVL).
        A diferença de altura entre as subárvores esquerda e direita de qualquer
        nó não é maior que 1.
        """
        is_balanced_flag, _ = self._check_balance(self.root)
        return is_balanced_flag

    def is_unbalanced(self):
        """Retorna True se a árvore não for balanceada."""
        return not self.is_balanced()


# --- Bloco Principal com o Menu Interativo ---
if __name__ == "__main__":
    
    values = []
    print("--- Criador de Árvore Binária ---")
    print("Digite os números que deseja inserir na árvore, um por um.")
    print("Quando terminar, digite 'fim' e pressione Enter.")
    print("-" * 35)

    while True:
        user_input = input("Digite um número (ou 'fim' para terminar): ")
        
        # Converte a entrada para minúsculas para o caso de o usuário digitar 'FIM' ou 'Fim'
        if user_input.lower() == 'fim':
            break
        
        # Tenta converter a entrada para um número inteiro
        try:
            number = int(user_input)
            values.append(number)
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro ou 'fim'.")
            
    # Se o usuário inseriu pelo menos um valor, cria e analisa a árvore
    if values:
        # Instanciando a árvore
        tree = BinaryTree()

        # Inserindo os valores fornecidos pelo usuário
        for value in values:
            tree.insert_level_order(value)

        print("\n" + "=" * 35)
        print(f"Árvore após a inserção de {values}:\n")
        
        # Percursos
        print("in-order:   ", ' '.join(map(str, tree.inorder(tree.root))))
        print("pre-order:  ", ' '.join(map(str, tree.preorder(tree.root))))
        print("pos-order:  ", ' '.join(map(str, tree.postorder(tree.root))))
        print("level-order:", ' '.join(map(str, tree.level_order())))

        print("\nClassificação da árvore:")
        if tree.is_complete():
            print("- Completa")
        if tree.is_perfect():
            print("- Perfeita")
        if tree.is_regular():
            print("- Regular")
        if tree.is_balanced():
            print("- Balanceada")
        if tree.is_unbalanced():
            print("- Não Balanceada")
        print("=" * 35)

    else:
        print("\nNenhum valor foi inserido. Encerrando o programa.")