from flask import Flask, request, render_template, redirect
import boto3

app = Flask(__name__)

s3 = boto3.client('s3')
BUCKET_NAME = "test-bucket-unique11"

@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        file = request.files["file"]
        if file:
            s3.upload_fileobj(file, BUCKET_NAME, file.filename)
            return redirect("/")

    files = s3.list_objects_v2(Bucket=BUCKET_NAME)
    file_names = []
    if "Contents" in files:
        file_names = [f["Key"] for f in files["Contents"]]

    return render_template("index.html", files=file_names)

@app.route("/download/<filename>")
def download_file(filename):
    url = s3.generate_presigned_url(
        'get_object',
        Params={'Bucket': BUCKET_NAME, 'Key': filename},
        ExpiresIn=3600
    )
    return redirect(url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)



