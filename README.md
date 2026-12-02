# Picos de ouvintes — Rádio Basílica de Nazaré

Robô que, a cada minuto, lê o servidor da rádio (`s05.w3bserver.com:20011`) e guarda em `picos.json`
o maior número de ouvintes do **dia, semana, mês, ano** e o **recorde**. O aplicativo da Basílica lê esse
arquivo e mostra na tela da Rádio.

Conta todo mundo que ouve pelo servidor: app, site da Basílica, RadiosNet e outros players.

## Como colocar no ar (uma vez só)

1. Entre em https://github.com/new
2. **Repository name:** `radio-basilica-picos`
3. Marque **Public** (o app precisa conseguir ler o arquivo; aqui só tem números de ouvintes).
4. Clique em **Create repository**.
5. Na página que abrir, clique em **uploading an existing file**.
6. Arraste para lá **tudo** desta pasta: `registrar_picos.py`, `picos.json`, `README.md` e a pasta `.github`.
   - A pasta `.github` começa com ponto e pode estar escondida no Windows. No Explorador de Arquivos:
     **Exibir → Mostrar → Itens ocultos**.
7. Clique em **Commit changes**.
8. Vá na aba **Actions**. Se pedir, clique em **I understand my workflows, go ahead and enable them**.
9. Clique em **Picos da Rádio → Run workflow → Run workflow** para rodar a primeira vez.

Pronto: a partir daí ele roda sozinho. Cada rodada fica ~6 h ligada lendo a cada minuto, e a seguinte já espera na fila.

## Observações

- Os picos começam a contar do dia em que o robô foi ligado.
- O arquivo só muda (e só gera commit) quando algum pico sobe ou vira o dia/semana/mês/ano.
- O GitHub desliga robôs de repositórios **sem nenhuma atividade por 60 dias**. Como o robô salva os picos
  sempre que viram o dia, isso não deve acontecer; se acontecer, é só entrar em **Actions** e ligar de novo.
