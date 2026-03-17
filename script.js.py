// إضافة تفاعل عند الضغط على الزر
document.getElementById('actionBtn').addEventListener('click', function() {
    alert('شكراً لزيارتك! البرمجة هي مفتاح المستقبل.');
    
    // تغيير لون الخلفية بشكل عشوائي عند الضغط
    const colors = ['#3498db', '#e74c3c', '#2ecc71', '#9b59b6'];
    const randomColor = colors[Math.floor(Math.random() * colors.length)];
    document.body.style.backgroundColor = randomColor;
});
