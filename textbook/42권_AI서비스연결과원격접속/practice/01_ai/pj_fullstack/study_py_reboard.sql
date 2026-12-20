-- 41권 (40권과 같음) · 9 실습 45 연습용 게시판 표 (수업 10/20 reboard_maria.sql과 같은 모양, 표 이름과 글쓴이만 다름)
-- 수업의 reboard 표나 다른 표는 건드리지 않습니다.
DROP TABLE IF EXISTS study_py_reboard;
CREATE TABLE study_py_reboard (
    idx BIGINT(20) AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(20),
    subject VARCHAR(40),
    content VARCHAR(50),
    regdate TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO study_py_reboard (name, subject, content) VALUES
    ('홍길동', '제목1', '내용1'),
    ('이순신', '제목2', '내용2'),
    ('강감찬', '제목3', '내용3'),
    ('유관순', '제목4', '내용4'),
    ('안중근', '제목5', '내용5'),
    ('김유신', '제목6', '내용6'),
    ('장영실', '제목7', '내용7'),
    ('정약용', '제목8', '내용8'),
    ('신사임당', '제목9', '내용9'),
    ('허준', '제목10', '내용10'),
    ('이황', '제목11', '내용11'),
    ('이순신', '제목12', '내용12'),
    ('황희', '제목13', '내용13'),
    ('최무선', '제목14', '내용14'),
    ('김구', '제목15', '내용15'),
    ('윤동주', '제목16', '내용16'),
    ('안창호', '제목17', '내용17'),
    ('을지문덕', '제목18', '내용18'),
    ('이순신', '제목19', '내용19');
SELECT * FROM study_py_reboard ORDER BY idx DESC;
