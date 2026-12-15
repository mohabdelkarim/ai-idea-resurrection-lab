# [Question] Use arrow functions or bind manually in es6 classes? Any performance difference?

**Repository:** [facebook/react](https://github.com/facebook/react)
**Issue:** [facebook/react#9851](https://github.com/facebook/react/issues/9851)
**Reactions:** 146 👍
**Created:** 2017-06-05T15:20:40Z
**Last Activity:** 2020-01-28T20:52:29Z
**Labels:** 

---

## Original Description

In terms of performance, is there any difference between using arrow functions and bind manually when using es6 classes? Using arrow functions the methods are not on the class prototype, it will be on the class instance only. Using bind will attach the methods to class prototype. It sounds like bind manually will have better performance, does that mean we should consider using bind instead of arrow functions for class methods? 

Any suggestions or comments are really appreciated!

So in terms of performance, would you recommend using
```javascript
class MyComponent extends React.Component {
  constructor(props) {
    super(props)
  }

  methodA = () => { ... }
}
```
or
```javascript
class MyComponent extends React.Component {
  constructor(props) {
    super(props)
    this.methodA = this.methodA.bind(this)
  }

  methodA() { ... }
}
```

---

*Resurrected by Resurrection Bot 🧬*
