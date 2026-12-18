// 수업의 trim.js와 같은 역할: 앞뒤 공백 지우기
function trim(s) {
    return s.replace(/^\s+|\s+$/g, "");
}
