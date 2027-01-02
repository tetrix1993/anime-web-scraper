var textPrefix;
var inputFirstNum;
var inputSecondNum;
var inputThirdNum;
var inputIncrementSecond;
var inputIncrementThird;
var inputImageCount;
var inputEpisodeStart;
var inputEpisodeEnd;
var divOutput;

function initPage() {
	textPrefix = document.getElementById("prefix");
	inputFirstNum = document.getElementById("firstNum");
	inputSecondNum = document.getElementById("secondNum");
	inputThirdNum = document.getElementById("thirdNum");
	inputIncrementSecond = document.getElementById("incrementSecond");
	inputIncrementThird = document.getElementById("incrementThird");
	inputImageCount = document.getElementById("imageCount");
	inputEpisodeStart = document.getElementById("episodeStart");
	inputEpisodeEnd = document.getElementById("episodeEnd");
	divOutput = document.getElementById("output");
}

function validateInput() {
	var inputList = [inputFirstNum, inputSecondNum, inputThirdNum,
		inputIncrementSecond, inputIncrementThird, inputImageCount,
		inputEpisodeStart, inputEpisodeEnd];
	for (var i = 0; i < inputList.length; i++) {
		if (Number.isNaN(parseInt(inputList[i].value)))
			return false;
	}
	
	if (parseInt(inputEpisodeStart.value) < 1) {
		inputEpisodeStart.value = 1;
	}
	if (parseInt(inputEpisodeEnd.value) < parseInt(inputEpisodeStart.value)) {
		inputEpisodeEnd.value = parseInt(inputEpisodeStart.value);
	}
	return true;
}

function generateEpisodeDiv(episode, first, second, third, imageCount) {
	var divTopElement = document.createElement("div");
	divTopElement.id = "div-episode-" + episode;
	
	var divTitle = document.createElement("div");
	divTitle.id = "div-episode-title-" + episode;
	var spanTitle = document.createElement("span");
	spanTitle.innerText = "Episode " + episode.toString();
	divTitle.appendChild(spanTitle);
	divTopElement.appendChild(divTitle);
	
	var divImage = document.createElement("div");
	divImage.id = "div-episode-image-" + episode;
	
	for (var i = 0; i < imageCount; i++) {
	    var imageTag = generateImageTag(first, second, third + i);
		divImage.appendChild(imageTag);
	}
	divTopElement.appendChild(divImage);
	return divTopElement;
}

function generateImageTag(num1, num2, num3) {
	var imgTag = document.createElement("img");
	imgTag.src = textPrefix.value + "/core_sys/images/contents/" + num1.toString().padStart(8, "0") + "/block/"
		+ num2.toString().padStart(8, "0") + "/"
		+ num3.toString().padStart(8, "0") + ".jpg";
	imgTag.classList.add("coresys-img");
	return imgTag;
}

function run() {
	if (!validateInput()) {
		alert("Validation error");
		return;
	}
	divOutput.innerHTML = "";
	
	var first = parseInt(inputFirstNum.value);
	var second = parseInt(inputSecondNum.value);
	var third = parseInt(inputThirdNum.value);
	var incrementSecond = parseInt(inputIncrementSecond.value);
	var incrementThird = parseInt(inputIncrementThird.value);
	var imageCount = parseInt(inputImageCount.value);
	var firstEpisode = parseInt(inputEpisodeStart.value);
	var lastEpisode = parseInt(inputEpisodeEnd.value);
	
	var i = 0;
	var currentEpisode = firstEpisode;
	while (currentEpisode <= lastEpisode) {
		var episodeDiv = generateEpisodeDiv(currentEpisode, first + i,
											second + incrementSecond * i,
											third + incrementThird * i, imageCount);
		divOutput.appendChild(episodeDiv);
		if (currentEpisode != lastEpisode) {
			divOutput.appendChild(document.createElement("hr"));
		}
		currentEpisode++;
		i++;
	}
}

