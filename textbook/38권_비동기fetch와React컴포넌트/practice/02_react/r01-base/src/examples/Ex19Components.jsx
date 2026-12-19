// 38권 · 9 실습 19 컴포넌트로 나누기 (수업 10/19 React-컴포넌트)
function StudyComp() { // 방법1: 함수 선언
  return (
    <>
      <li>학습</li>
      <ul>
        <li>Python</li>
        <li>Maria</li>
        <li>Django</li>
        <li>React</li>
      </ul>
    </>
  )
}

const HobbyComp = function () { // 방법2: 함수 표현식
  return (
    <>
      <li>취미</li>
      <ul>
        <li>수영</li>
        <li>헬쓰</li>
        <li>여행</li>
        <li>주짓수</li>
      </ul>
    </>
  )
}

const FormComp = () => ( // 방법3: 화살표 함수 (JSX 하나를 바로 돌려줌)
  <form>
    <select name="gubun">
      <option value="study">학습</option>
      <option value="hobby">취미</option>
    </select>
    <input type="text" name="title" />
    <input type="submit" value="추가" />
  </form>
)

function Ex19Components() {
  return (
    <>
      <h2>React-컴포넌트</h2>
      <ol>
        <StudyComp />
        <HobbyComp />
        <FormComp />
        <StudyComp />
      </ol>
    </>
  )
}

export default Ex19Components
