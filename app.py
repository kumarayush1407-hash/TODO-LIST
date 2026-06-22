from flask import Flask, request,render_template,url_for,flash,redirect
app=Flask(__name__)
tasks=[]
@app.route("/", methods=["GET","POST"])
def home():
    if request.method=="POST":
        task=request.form["task"]
        tasks.append(task)
    return render_template("index.html", tasks=tasks)
@app.route("/delete/<int:index>")
def delete(index):
    tasks.pop(index)
    return redirect(url_for("home"))
if __name__=="__main__":
    app.run(debug=True)