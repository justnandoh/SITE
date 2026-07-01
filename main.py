from flask import Flask

app = Flask(__name__)
# route -> justnandoh.com/
# funcao -> o que voce quer exibir na pagina
# template

from views import *

if __name__ == '__main__':
    app.run(debug=True)