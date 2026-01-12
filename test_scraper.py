from youtube_comment_downloader import YoutubeCommentDownloader
import time

def test_scraper(url):
    downloader = YoutubeCommentDownloader()
    try:
        comments = downloader.get_comments_from_url(
            url,
            sort_by=0,
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            sleep=0.5
        )
        
        for i, comment in enumerate(comments):
            print(f"\nKomentar #{i+1}:")
            print(f"Penulis: {comment.get('author', 'N/A')}")
            print(f"Teks: {comment.get('text', 'N/A')}")
            print(f"Likes: {comment.get('votes', 0)}")
            print(f"Waktu: {comment.get('time', 'N/A')}")
            print("-"*50)
            
            if i >= 2:  # Ambil 3 komentar saja untuk test
                break
            time.sleep(0.5)
            
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == '__main__':
    test_scraper('https://www.youtube.com/watch?v=SzXMacu80o8')