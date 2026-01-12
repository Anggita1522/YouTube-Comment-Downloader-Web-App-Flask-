$(document).ready(function() {
    $('#commentForm').submit(async function(e) {
        e.preventDefault();
        const videoUrl = $('#videoUrl').val();
        const commentCount = $('#commentCount').val();
        
        $('.spinner-border').removeClass('d-none');
        $('#errorAlert').addClass('d-none');
        
        try {
            const response = await fetch('/download_comments', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: new URLSearchParams({
                    'video_url': videoUrl,
                    'jumlah_komentar': commentCount
                })
            });
            
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.message || 'Unknown error');
            }

            if (data.status === 'success') {
                // Update preview table
                const previewHtml = data.data.map(comment => `
                    <tr>
                        <td>${comment.username}</td>
                        <td>${comment.komentar}</td>
                        <td>${comment.jumlah_like}</td>
                        <td>${comment.waktu_komentar}</td>
                    </tr>
                `).join('');
                $('#previewTable').html(previewHtml);
                
                $('#downloadCsv').off('click').click(() => {
                    window.location.href = `/download/${data.files.csv}`;
                });
                
                $('#downloadExcel').off('click').click(() => {
                    window.location.href = `/download/${data.files.excel}`;
                });
                
                $('#resultSection').removeClass('d-none');
            } else {
                showError(data.message);
            }
        } catch (error) {
            showError(error.message || 'Terjadi kesalahan saat memproses');
        } finally {
            $('.spinner-border').addClass('d-none');
        }
    });

    function showError(message) {
        console.error('Error:', message);
        $('#errorAlert').text(message).removeClass('d-none');
        $('#resultSection').addClass('d-none');
        window.scrollTo(0, 0);
    }
});