from flask import Flask, render_template, request, send_file
from youtube_comment_downloader import YoutubeCommentDownloader
import pandas as pd
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        video_url = request.form['video_url']
        jumlah_komentar = int(request.form['jumlah'])
        downloader = YoutubeCommentDownloader()
        comments = downloader.get_comments_from_url(video_url, sort_by=0)
        
        data = []
        for i, comment in enumerate(comments):
            if i >= jumlah_komentar:
                break
            data.append({
                'username': comment.get('author'),
                'komentar': comment.get('text'),
                'waktu_komentar': comment.get('time'),
                'jumlah_like': comment.get('votes')
            })
        
        df = pd.DataFrame(data)
        df.to_csv("downloads/komentar_detail.csv", index=False)
        df.to_excel("downloads/komentar_detail.xlsx", index=False)

        return render_template('index.html', komentar=data, success=True)

    return render_template('index.html', komentar=None, success=False)

@app.route('/download/<format>')
def download_file(format):
    if format == "csv":
        return send_file("downloads/komentar_detail.csv", as_attachment=True)
    elif format == "xlsx":
        return send_file("downloads/komentar_detail.xlsx", as_attachment=True)
    else:
        return "Format tidak dikenali"

if __name__ == '__main__':
    app.run(debug=True)
