// 38권 · 9 실습 24 해답
function ProfileCard({ name, age, skills }) {
  return (
    <div className="card">
      <h3>{name} ({age + 1}살이 될 예정)</h3>
      <ul>
        {/* 중괄호를 빼면 바로 돌려줌 (또는 { return ... }) */}
        {skills.map((s) => <li key={s}>{s}</li>)}
      </ul>
    </div>
  )
}

function Fill24() {
  return (
    <>
      {/* 이름은 name, 숫자는 중괄호 */}
      <ProfileCard name="홍길동" age={20} skills={['Python', 'React']} />
    </>
  )
}

export default Fill24
