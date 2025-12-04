var styles = {color : 'red'}
var styles2 = {color: 'yellow'}

var Header = React.createClass({
    render :function () {
        return (
            <div>
            <h3>{this.props.name}</h3>
            <h2>This is a header component</h2>
                </div>
        );
    }
});

var Footer = React.createClass({
    getInitialState :function () {
        return {
            user : 'edureka'
        }

    },

    render :function () {
        setTimeout( () => {this.setState({ user: 'FCC', id : '303'})}, 2000)
        return (
            <div>
                <h1>User is :{this.state.user} 
                    <br/>ID is :{this.state.id}</h1>
            <h2>This is a footer component</h2>
            </div>
        );
    }
});

var Mycomponent = React.createClass({
    render :function () {
            return(
                <div style={styles}>

                <h1 style={styles2}>Hello World </h1>
                <h2>My first React project</h2>
                <h3>Sum is : (4 + 4)</h3>
                <Header name= "Alex"/>
                <Header name= "Alex"/>
                <Footer/>
                </div>
            );
    }
});

ReactDom.render(
    <Mycomponent/>, document.getElementById('content')
);