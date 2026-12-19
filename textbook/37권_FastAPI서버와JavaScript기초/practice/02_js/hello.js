// 37권 · 9 실습 1 브라우저에서 실행하는 JavaScript (수업 10/15 hello.js)
console.log('안녕 JS^^')
let a // 선언
a = 3 // 값 넣기(초기화)
console.log('a', a)
console.log(`a ${a}`)
let div = document.getElementById('divId')
console.log(`div.nodeName ${div.nodeName}`)
div.innerHTML = "<font color='red'>테스트</font>"
