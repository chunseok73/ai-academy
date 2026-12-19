// 38권 · 9 실습 24 빈칸 채우기: 프로필 카드
// "빈칸" 표시가 있는 세 줄만 고쳐서, 렌더링 결과가 완성 조건과 같게 만듭니다.
// 확인: node tools/render.mjs src/practice/Fill24.jsx   (r01-base 폴더에서)
function ProfileCard({ name, age, skills }) {
  return (
    <div className="card">
      <h3>{name} ({age + 1}살이 될 예정)</h3>
      <ul>
        {/* 빈칸 2: 목록이 하나도 안 나옴 */}
        {skills.map((s) => { <li key={s}>{s}</li> })}
      </ul>
    </div>
  )
}

function Fill24() {
  return (
    <>
      {/* 빈칸 1: 이름이 안 나옴 / 빈칸 3: 나이 + 1이 이상함 */}
      <ProfileCard title="홍길동" age="20" skills={['Python', 'React']} />
    </>
  )
}

export default Fill24
