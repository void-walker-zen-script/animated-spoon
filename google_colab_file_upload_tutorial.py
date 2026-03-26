# Google Colab File Upload Tutorial

Google Colab is a powerful tool for data analysis and machine learning that allows you to run code in the cloud. Sometimes, you need to upload files to your Colab environment to work with them. This tutorial will explain how to upload files in Google Colab.

## Method 1: Using the File Upload Widget

1. **Import the Libraries**: To begin, you need to import the necessary libraries for file upload. You'll be using the `files` module from `google.colab` library.

    ```python
    from google.colab import files
    ```

2. **Upload Your Files**: Use the `upload` method to let Colab prompt you to choose files to upload.

    ```python
    uploaded = files.upload()
    ```

3. **Access the Uploaded Files**: After upload, you can access the file names and data. The uploaded files are stored in a dictionary-like object called `uploaded`.

    ```python
    for filename in uploaded.keys():
        print('User uploaded file: {name} with length {length} bytes'.format(name=filename, length=len(uploaded[filename])))
    ```

## Method 2: Using Google Drive

Alternatively, you can upload files directly to your Google Drive and access them from Colab:

1. **Mount Your Drive**: First, you must mount your Google Drive for access.

    ```python
    from google.colab import drive
    drive.mount('/content/drive')
    ```

2. **Access Your Files**: You can now access your files using standard file paths, starting with `/content/drive/My Drive/`.

    ```python
    !ls /content/drive/My\ Drive/
    ```

## Conclusion
Using Google Colab's file upload options, you can easily integrate your files into your coding workflow, whether through direct uploads or Google Drive.
