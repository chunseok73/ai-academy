// 38권 · 9 실습 25 해답: MyComps.jsx
export function Title({ text }) {
  return <h2>{text}</h2>
}

export function ItemList({ title, items }) {
  return (
    <>
      <li>{title}</li>
      <ul>
        {items.map((item) => <li key={item}>{item}</li>)}
      </ul>
    </>
  )
}

export const Badge = ({ label, color = 'gray' }) => (
  <span className="badge" style={{ color }}>{label}</span>
)

export default function App() {
  return (
    <>
      <Title text="오늘의 공부" />
      <ol>
        <ItemList title="학습" items={['Python', 'React']} />
        <ItemList title="취미" items={['수영']} />
      </ol>
      <Badge label="NEW" color="red" />
    </>
  )
}
