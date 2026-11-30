# Respostas — Reflexão sobre os paradigmas

Nome:Emannuel Bezerra de Castro
Matrícula:2537999

## 1. Orientação a objetos
A principal vantagem foi a organização. Cada coisa ficou no seu lugar: o `Produto` cuida do próprio preço e do imposto, e o `Carrinho` cuida dos itens e dos totais. O encapsulamento com `@property` garantiu que o preço nunca fosse negativo, nem na criação nem depois. A herança evitou repetir código, já que as três subclasses só mudam o método `aliquota()`. As dificuldades foram entender como `property` e setter funcionam juntos (o valor real fica em `_preco`) e controlar o estado do carrinho, que muda a cada `adicionar` e `remover`. Também foi preciso validar muitos casos de erro, como tipo errado e quantidade inválida.

## 2. Programação funcional
A vantagem foi o código ficar curto e previsível: cada função recebe dados e devolve um resultado, sem alterar nada fora dela. Isso facilita os testes, porque a mesma entrada sempre dá a mesma saída, e a lista original nunca é modificada. `map`, `filter` e `sorted` deixaram as operações bem diretas. A dificuldade foi mudar a forma de pensar sem `for` e `while`, trocando laços por `map`, `sum` e `filter`. Também deu trabalho entender a closure de `criar_calculadora` e a ordem da composição (da direita para a esquerda) em `compor`. Além disso, o `filter` devolve um iterador, então foi preciso converter para lista.

## 3. Comparação
Para uma nova categoria, como "redução de 30%" (paga 70% da alíquota padrão, ou seja, 0.175):

- **OO:** criar uma nova subclasse, `ProdutoReducao30`, com `aliquota()` retornando `ALIQUOTA_PADRAO * 0.7`. O `Carrinho` não muda, porque ele só chama `imposto()`.
- **Funcional:** incluir `"reducao_30": 0.175` no dicionário `ALIQUOTAS` e na tabela interna de `criar_calculadora`. As outras funções, e o relatório, que percorre `ALIQUOTAS`, passam a usar a categoria automaticamente.

Nesse trabalho, a versão funcional foi mais fácil de alterar, porque a regra está em dados (um dicionário) e não em código. A versão OO tem a vantagem de não mexer em nada que já funciona, só acrescentar uma classe.

## 4. Alíquota zero
Porque alíquota zero não é isenção. Na isenção, a operação sai da cobrança e o cálculo não acontece. Na alíquota zero, o imposto existe e é calculado normalmente, só que o resultado é zero (base × 0% = R$ 0,00). No código, `ProdutoCestaBasica.aliquota()` retorna `0.0` e o `imposto()` roda como em qualquer produto, devolvendo `0.0`. Isso é polimorfismo: todos os produtos respondem ao mesmo método, cada um com a sua regra. Juridicamente, isso mantém os créditos das etapas anteriores, e o benefício chega de forma mais completa ao consumidor.