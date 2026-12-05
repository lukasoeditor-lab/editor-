import json
A0 = 4185.8
P = [  # páginas: linhas de (palavra em português, início da palavra correspondente na fala em espanhol, 's' = serifa)
 [[('E',4185.98),('o',4186.32),('que',4186.44),('me',4186.54),('chama',4186.64)],[('atenção',4186.88,'s')]],
 [[('é',4187.36),('que',4188.00),('Jesus',4188.12),('é',4188.58)],[('muito',4189.30),('maior',4189.96,'s')]],
 [[('que',4190.46),('a',4191.12),('nossa',4191.30)],[('culpa',4191.78,'s')]],
 [[('Alguém',4192.80),('pode',4193.06)],[('louvar',4193.42),('a',4193.80),('Deus?',4193.92,'s')]],
 [[('Jesus',4194.44),('é',4195.04),('muito',4195.74)],[('maior',4196.24),('que',4196.70),('a',4197.50),('queda',4197.74,'s')]],
 [[('Jesus',4198.86),('é',4199.12),('muito',4199.94)],[('maior',4200.34),('que',4200.70),('o',4200.94),('pecado',4201.06,'s')]],
 [[('O',4202.18),('sepulcro',4202.40)],[('é',4203.00),('pequeno',4203.32,'s')]],
 [[('mas',4204.56),('a',4205.02),('promessa',4205.36)],[('do',4206.20),('milagre',4206.54,'s')]],
 [[('é',4207.30),('grande',4208.10,'s')]],
 [[('A',4209.48),('morte',4209.64),('não',4210.26),('teve',4210.56)],[('a',4211.00),('última',4211.52),('palavra',4212.22,'s')]],
 [[('Os',4213.70),('homens',4213.98),('não',4214.56),('tiveram',4214.94)],[('a',4215.72),('última',4216.16),('palavra',4216.64,'s')]],
 [[('Herodes',4217.74),('não',4218.54),('teve',4218.84)],[('a',4219.24),('última',4219.80),('palavra',4220.24,'s')]],
 [[('A',4221.34),('cruz',4221.62),('não',4222.16),('teve',4222.34)],[('a',4222.70),('última',4223.18),('palavra',4223.62,'s')]],
 [[('Deus',4224.82,'s'),('sim',4225.24)],[('teve',4226.28),('a',4227.04),('última',4227.68),('palavra',4228.30,'s')]],
]
pags = [{'linhas': [[[w[0], round(w[1] - A0, 3)] + (['s'] if len(w) > 2 else []) for w in l] for l in pg]} for pg in P]
r = {'dur': 43.2, 'base': 'prep/base.mp4', 'voz': 'prep/voz.wav',
     'musica': '/tmp/work/mus2/purificame_loop.wav', 'musica_nome': 'Purifícame (com voz)', 'musica_abaixo_db': 12,
     'handle': {'nome': 'PR. WILTON SANTOS', 'arroba': '@prwiltonsantos', 'foto': '/tmp/work/w2/foto.jpg', 'verificado': True},
     'abre': 0.8, 'fecha': 1.2, 'clarao': [16.3, 35.5], 'paginas': pags}
json.dump(r, open('/tmp/work/es9/roteiro.json', 'w'), ensure_ascii=False, indent=1)
print(len(pags), 'páginas')
