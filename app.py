import asyncio
import os
from flask import Flask, request, send_file
import edge_tts

app = Flask(__name__)

@app.route('/synthesize')
def synthesize():
    text = request.args.get('text', 'Salom')
    voice = request.args.get('voice', 'uz-UZ-SardorNeural')
    output_file = 'output.mp3'
    asyncio.run(edge_tts.Communicate(text, voice).save(output_file))
    return send_file(output_file, mimetype='audio/mpeg')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
